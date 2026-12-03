open Names
open Declarations

let count = ref 0

let row fields =
  incr count;
  let hex s =
    String.concat "" (List.init (String.length s)
      (fun i -> Printf.sprintf "%02x" (Char.code s.[i]))) in
  Printf.printf "SRES2 %s\n%!" (String.concat ":" (List.map hex fields))

let dir = Libnames.dirpath_of_string
let env () = Global.env ()
let pp_type t =
  let e = env () in
  Pp.string_of_ppcmds (Printer.pr_ltype_env e (Evd.from_env e) t)

let rec library = function
  | ModPath.MPfile dp -> DirPath.to_string dp
  | ModPath.MPdot (mp, _) -> library mp
  | ModPath.MPbound _ -> failwith "unresolved functor parameter"

let emit tag kind kn ty =
  row [tag; kind; KerName.to_string kn; library (KerName.modpath kn); ty]

let constant = Constant.canonical
let mind = MutInd.canonical
let subject = function
  | GlobRef.ConstRef c -> constant c
  | GlobRef.IndRef (m, _) | GlobRef.ConstructRef ((m, _), _) -> mind m
  | GlobRef.VarRef _ -> failwith "unexpected section variable"

let flag n b = row ["flag"; n; string_of_bool b]
let environment () =
  let e = env () in
  let f = Environ.typing_flags e in
  flag "guard" f.check_guarded;
  flag "positive" f.check_positive;
  flag "universes" f.check_universes;
  flag "impredicative-set" f.impredicative_set;
  flag "indices-matter" f.indices_matter;
  flag "uip" f.allow_uip;
  flag "sprop" f.sprop_allowed;
  flag "rewrite-rules" (Environ.rewrite_rules_allowed e);
  Sres_api.flags flag f

(* The query starts with -noinit. The probe subscribes before an explicit
   Prelude Require and sees successful file interning, including dependencies. *)
let interned = ref DirPath.Map.empty
let () =
  ignore (Feedback.add_feeder (fun event ->
    match event.Feedback.contents with
    | Feedback.FileLoaded (name, path) ->
        let dp = dir name in
        let files = match DirPath.Map.find_opt dp !interned with
          | Some files -> files | None -> [] in
        if not (List.mem path files) then interned := DirPath.Map.add dp (path :: files) !interned
    | _ -> ()))

let paths () =
  List.iter (fun p -> row ["loadpath"; DirPath.to_string (Loadpath.logical p);
                          Loadpath.physical p]) (Loadpath.get_load_paths ());
  List.iter (fun dp ->
    let name = DirPath.to_string dp in
    match DirPath.Map.find_opt dp !interned, Loadpath.locate_absolute_library dp with
    | Some [loaded], Ok resolved -> row ["library"; name; loaded; resolved]
    | _ -> row ["unlocated"; name])
    (Library.loaded_libraries ())

let bypasses kn f is_ind =
  let report b kind = if not b then emit "local" kind kn "" in
  report f.check_guarded "GUARD";
  report f.check_universes "UNIVERSES";
  if is_ind then report f.check_positive "POSITIVITY";
  if f.impredicative_set || f.allow_uip || Sres_api.extra_local_flags f then
    row ["unsupported-flags"; KerName.to_string kn]

let rec inventory mp mb =
  let open Mod_declarations in
  match mod_type mb, mod_expr mb with
  | NoFunctor fields, FullStruct ->
      List.iter (fun (label, field) ->
        let kn = KerName.make mp label in
        match field with
        | SFBconst cb ->
            emit "owned" "CONSTANT" kn "";
            bypasses kn cb.const_typing_flags false;
            (match cb.const_body with
             | Undef _ -> emit "local" "AX_OR_ADM" kn (pp_type cb.const_type)
             | Symbol _ -> row ["unsupported-flags"; KerName.to_string kn]
             | _ -> ())
        | SFBmind ib ->
            emit "owned" "INDUCTIVE_BLOCK" kn "";
            bypasses kn ib.mind_typing_flags true;
            if Sres_api.extra_inductive ib then emit "local" "INDICES" kn ""
        | SFBmodule child -> inventory (ModPath.MPdot (mp, label)) child
        | SFBmodtype _ -> ()
        | SFBrules _ -> row ["unsupported-flags"; KerName.to_string kn])
        fields
  | _ -> row ["unsupported-inventory"; ModPath.to_string mp]

let find_target s =
  let q = Libnames.qualid_of_string s in
  match Nametab.locate_all q with
  | [] -> row ["target-missing"; s]; None
  | [r] ->
      let exact = Nametab.path_of_global r |> Libnames.string_of_path in
      if String.equal s exact then Some r
      else (row ["target-missing"; s]; None)
  | _ -> row ["target-ambiguous"; s]; None

(* Inspect the concrete declaration at its canonical path. In particular a
   sealed signature can expose an Undef where the actual body is opaque. *)
let concrete_fields mb =
  let open Mod_declarations in
  match mod_type mb, mod_expr mb with
  | NoFunctor fields, FullStruct -> fields
  | NoFunctor _, Struct (_, fields) -> fields
  | _ -> raise Not_found

let field_at kn =
  let open Mod_declarations in
  let rec fields_at = function
    | ModPath.MPfile _ as root -> concrete_fields (Environ.lookup_module root (env ()))
    | ModPath.MPdot (parent, label) ->
        (match List.assoc label (fields_at parent) with
         | SFBmodule child -> concrete_fields child
         | _ -> raise Not_found)
    | ModPath.MPbound _ -> raise Not_found
  in
  let mp, label = KerName.repr kn in
  List.assoc label (fields_at mp)

let closure access s =
  match find_target s with
  | None -> ()
  | Some r ->
      row ["target"; s; KerName.to_string (subject r)];
      let visited = ref KerName.Set.empty in
      let report kind kn ty = emit "dependency" kind kn ty in
      let incomplete reason name = row ["unsupported-dependency"; reason; name] in
      let with_declaration kn inspect =
        if not (KerName.Set.mem kn !visited) then begin
          visited := KerName.Set.add kn !visited;
          match field_at kn with
          | field -> inspect field
          | exception e when CErrors.noncritical e ->
              incomplete "DECLARATION_UNAVAILABLE" (KerName.to_string kn)
        end
      in
      let flags kn f is_ind =
        if not f.check_guarded then report "GUARD" kn "";
        if not f.check_universes then report "UNIVERSES" kn "";
        if is_ind && not f.check_positive then report "POSITIVITY" kn "";
        if f.impredicative_set || f.allow_uip || Sres_api.extra_local_flags f then
          incomplete "FLAGS_UNKNOWN" (KerName.to_string kn)
      in
      let rec visit_term t =
        (match Constr.kind t with
         | Const (c, _) -> visit_constant (constant c)
         | Ind ((m, _), _) | Construct (((m, _), _), _) -> visit_inductive (mind m)
         | Case (ci, _, _, _, _, _, _) -> visit_inductive (mind (fst ci.ci_ind))
         | Proj (p, _, _) -> visit_inductive (mind (Projection.mind p))
         | Var _ | Meta _ | Evar _ -> incomplete "OPEN_TERM" s
         | _ -> ());
        (* This visits the stored case return, parameters, inversion indices,
           scrutinee and branches, even for an empty non-dependent match. *)
        Constr.iter visit_term t
      and visit_constant kn =
        with_declaration kn (function
          | SFBconst cb ->
              flags kn cb.const_typing_flags false;
              visit_term cb.const_type;
              (match cb.const_body with
               | Undef _ ->
                   (match pp_type cb.const_type with
                    | ty -> report "AX_OR_ADM" kn ty
                    | exception e when CErrors.noncritical e ->
                        incomplete "ASSUMPTION_TYPE_UNAVAILABLE" (KerName.to_string kn))
               | Def t -> visit_term t
               | OpaqueDef opaque ->
                   (match Global.force_proof access opaque with
                    | (t, _) -> visit_term t
                    | exception e when CErrors.noncritical e ->
                        incomplete "OPAQUE_BODY_UNAVAILABLE" (KerName.to_string kn))
               | Primitive _ -> ()
               | Symbol _ -> incomplete "REWRITE_SYMBOL" (KerName.to_string kn))
          | _ -> incomplete "DECLARATION_UNAVAILABLE" (KerName.to_string kn))
      and visit_inductive kn =
        with_declaration kn (function
          | SFBmind mb ->
              flags kn mb.mind_typing_flags true;
              if Sres_api.extra_inductive mb then report "INDICES" kn "";
              let visit_decl = function
                | Context.Rel.Declaration.LocalAssum (_, t) -> visit_term t
                | Context.Rel.Declaration.LocalDef (_, b, t) -> visit_term t; visit_term b
              in
              List.iter visit_decl mb.mind_params_ctxt;
              Array.iter (fun p ->
                visit_term p.mind_user_arity;
                List.iter visit_decl p.mind_arity_ctxt;
                Array.iter visit_term p.mind_user_lc)
                mb.mind_packets;
              Sres_api.projection_types visit_term mb
          | _ -> incomplete "DECLARATION_UNAVAILABLE" (KerName.to_string kn))
      in
      (match r with
       | GlobRef.ConstRef c -> visit_constant (constant c)
       | GlobRef.IndRef (m, _) | GlobRef.ConstructRef ((m, _), _) -> visit_inductive (mind m)
       | GlobRef.VarRef _ -> incomplete "OPEN_TERM" s)

let run access mode name =
  count := 0;
  row ["begin"; mode; name];
  environment ();
  paths ();
  (match mode with
   | "environment" -> ()
   | "inventory" ->
       let mp = ModPath.MPfile (dir name) in
       inventory mp (Environ.lookup_module mp (env ()))
   | "target" -> closure access name
   | _ -> failwith "unknown probe mode");
  row ["end"; mode; name; string_of_int (!count - 1)]

(* Use Rocq query state with access to opaque proof terms. *)
let () =
  let open Vernacextend in
  let string_arg tail = TyNonTerminal (Extend.TUentry (Genarg.get_arg_tag Stdarg.wit_string), tail) in
  Sres_api.register
    [TyML (false,
      TyTerminal ("SresOracle", string_arg (string_arg TyNil)),
      (fun mode name ?loc:_ ~atts () ->
        Attributes.unsupported_attributes atts;
        Vernactypes.vtopaqueaccess (fun ~opaque_access -> run opaque_access mode name)),
      None)]
