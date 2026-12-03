open Declarations

let flags flag f = flag "eliminations" f.check_eliminations
let extra_local_flags f = not f.check_eliminations
let extra_inductive ib =
  Array.exists (fun p -> p.mind_relies_on_indices_not_mattering) ib.mind_packets

let assumptions access st r row =
  let theory, map = Assumptions.assumptions access st [r] in
  if theory.Printer.has_impredicative_set || theory.Printer.has_rewrite_rules then
    row ["unsupported-dependency"; "theory"];
  map

let extra_assumption ax report =
  match ax with
  | Printer.IndicesNotMattering m -> report "INDICES" (Names.MutInd.canonical m) ""
  | _ -> failwith "unknown assumption kind"

(* Declare a query with the same grammar on both supported APIs. *)
let register rules =
  let open Vernacextend in
  static_vernac_extend ~plugin:(Some "sres-oracle.probe") ~command:"SresOracle"
    ~classifier:(fun ~atts:_ _ -> classify_as_query) ~ignore_kw:false rules
