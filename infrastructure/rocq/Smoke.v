(* Public infrastructure smoke test only; not a CS001.2 experiment. *)
From Stdlib Require Import Lists.List.
Theorem sres_smoke_closed : True.
Proof. exact I. Qed.
Print Assumptions sres_smoke_closed.
