Require Import Stdlib.Logic.Classical_Prop.
Theorem t : forall P : Prop, P \/ ~ P.
Proof. exact classic. Qed.
