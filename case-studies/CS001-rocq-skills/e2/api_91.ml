let flags _ _ = ()
let extra_local_flags _ = false
let extra_inductive _ = false

let assumptions access st r _ =
  let term, _ = UnivGen.fresh_global_instance (Global.env ()) r in
  Assumptions.assumptions access st r term

let extra_assumption _ _ = failwith "unknown assumption kind"

(* Declare a query with the same grammar on both supported APIs. *)
let register rules =
  let open Vernacextend in
  static_vernac_extend ~plugin:(Some "sres-oracle.probe") ~command:"SresOracle"
    ~classifier:(fun ~atts:_ _ -> classify_as_query) rules
