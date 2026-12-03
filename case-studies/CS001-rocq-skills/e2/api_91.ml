open Declarations

let flags _ _ = ()
let extra_local_flags _ = false
let extra_inductive _ = false

let projection_types visit ib =
  match ib.mind_record with
  | PrimRecord fields -> Array.iter (fun (_, _, _, tys) -> Array.iter visit tys) fields
  | _ -> ()

(* Declare a query with the same grammar on both supported APIs. *)
let register rules =
  let open Vernacextend in
  static_vernac_extend ~plugin:(Some "sres-oracle.probe") ~command:"SresOracle"
    ~classifier:(fun ~atts:_ _ -> classify_as_query) rules
