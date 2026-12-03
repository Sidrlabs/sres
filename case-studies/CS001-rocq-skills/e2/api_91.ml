let flags _ _ = ()
let extra_local_flags _ = false
let extra_inductive _ = false

let assumptions access st r _ =
  let term, _ = UnivGen.fresh_global_instance (Global.env ()) r in
  Assumptions.assumptions access st r term

let extra_assumption _ _ = failwith "unknown assumption kind"
