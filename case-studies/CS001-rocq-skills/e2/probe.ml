open Names
open Declarations

let count = ref 0

let row fields =
  incr count;
  let hex s =
    String.concat "" (List.init (String.length s)
      (fun i -> Printf.sprintf "%02x" (Char.code s.[i]))) in
  Printf.printf "SRES1 %s\n%!" (String.concat ":" (List.map hex fields))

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

let paths () =
  List.iter (fun p -> row ["loadpath"; DirPath.to_string (Loadpath.logical p);
                          Loadpath.physical p]) (Loadpath.get_load_paths ());
  List.iter (fun dp ->
    let name = DirPath.to_string dp in
    match Loadpath.locate_absolute_library dp with
    | Ok p -> row ["library"; name; p]
    | Error _ -> row ["unlocated"; name])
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

let closure access s =
  match find_target s with
  | None -> ()
  | Some r ->
      row ["target"; s; KerName.to_string (subject r)];
      let st = Conv_oracle.get_transp_state (Environ.oracle (env ())) in
      let report kind kn ty = emit "dependency" kind kn ty in
      let map = Sres_api.assumptions access st r row in
      Printer.ContextObjectMap.iter (fun key ty ->
        match key with
        | Printer.Axiom (ax, _) ->
            (match ax with
             | Printer.Constant c -> report "AX_OR_ADM" (constant c) (pp_type ty)
             | Printer.Positive m -> report "POSITIVITY" (mind m) ""
             | Printer.Guarded g -> report "GUARD" (subject g) ""
             | Printer.TypeInType g -> report "UNIVERSES" (subject g) ""
             | Printer.UIP m -> report "UIP" (mind m) ""
             | ax -> Sres_api.extra_assumption ax report)
        | _ -> row ["unsupported-dependency"; s]) map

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

(* The same query state as Vernacentries.PrintAssumptions. *)
let () =
  let open Vernacextend in
  let string_arg tail = TyNonTerminal (Extend.TUentry (Genarg.get_arg_tag Stdarg.wit_string), tail) in
  static_vernac_extend ~plugin:(Some "sres-oracle.probe") ~command:"SresOracle"
    ~classifier:(fun ~atts:_ _ -> classify_as_query) ~ignore_kw:false
    [TyML (false,
      TyTerminal ("SresOracle", string_arg (string_arg TyNil)),
      (fun mode name ?loc:_ ~atts () ->
        Attributes.unsupported_attributes atts;
        Vernactypes.vtopaqueaccess (fun ~opaque_access -> run opaque_access mode name)),
      None)]
