open Declarations

let flags flag f = flag "eliminations" f.check_eliminations
let extra_local_flags f = not f.check_eliminations
let extra_inductive ib =
  Array.exists (fun p -> p.mind_relies_on_indices_not_mattering) ib.mind_packets

let projection_types visit ib =
  Array.iter (fun packet ->
    match packet.mind_record with
    | PrimRecord {tys; _} -> Array.iter visit tys
    | _ -> ()) ib.mind_packets

(* Declare a query with the same grammar on both supported APIs. *)
let register rules =
  let open Vernacextend in
  static_vernac_extend ~plugin:(Some "sres-oracle.probe") ~command:"SresOracle"
    ~classifier:(fun ~atts:_ _ -> classify_as_query) ~ignore_kw:false rules
