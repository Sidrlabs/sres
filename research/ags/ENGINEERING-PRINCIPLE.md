# System guarantees with nondeterministic components

**Fundamental engineering principle** · [SRES-D059](../../decisions/REGISTER.md#1a-engineering-decisions)

> Building a system with guaranteed properties does not in general require every component to be deterministic.
> Designers must establish and enforce the conditions under which the required properties hold for every
> admissible combination of component behaviors.

## What the system provides for agents

The system creates a deterministic environment for agents or enforces deterministic boundaries within
a variable environment. The agent chooses what to try. The system determines which effects it permits
and ensures that the actual effects stay within those limits under the stated assumptions.

- **Deterministic environment.** The complete state and input determine the next state of the environment.
- **Deterministic boundaries.** The rule version, relevant state and request determine the set of permitted
  effects. Several outcomes can lie inside that set. Two agents may produce different proofs of the same
  theorem while neither can change the theorem under review.

Include permissions, resource limits and relevant observations in the state. Make any dependence on time
or event order explicit. If the premises of a decision change before the effect occurs, recheck the decision.

## How to justify a guarantee

1. **Specify the property.** Name the system, the task and the points at which the property must hold.
   Cover intermediate actions whenever they could cause harm before a result is reviewed.
2. **Define the possibilities in advance.** State initial conditions, inputs, failure modes, scheduling,
   environmental assumptions and trusted components. Include attempts to cross a boundary. Excluding
   failed runs because they violate the property would make the argument circular.
3. **Enforce the boundary.** Identify what controls each effect, including actions through tools, delegated
   work, concurrent changes and recovery. An instruction to the agent leaves open the possibility of bypass.
4. **Show why the property follows.** Check that the initial conditions are attainable. For a state invariant,
   establish it initially and show that every permitted transition preserves it. Then show that the running
   system admits only transitions covered by the argument. A deterministic rule can still permit a wrong action.
5. **Check usefulness separately.** Refusing every request can preserve safety. Show whether useful success
   is possible, when it is inevitable and what resources it requires. Report measured rates separately.

## When the system changes itself

Knowledge gained by an agent can change the system's methods, tools or rules. The change itself is an action
subject to the current boundaries. A proposed rule cannot authorize its own installation.

For a property that must persist, justify it in the old version, across the transition and in the new version.
Account for work already in progress, including requests authorized under earlier rules. If circumstances
invalidate an assumption, suspend the affected guarantee until it has been justified again. Keep the old
claim and its limits in the record. A change to the required property needs an explicit new decision.

## Place in SRES

[AGS](CHARTER.md) gives the [candidate formulation over all executions](FOUNDATIONS.md#1-a-system-and-its-properties)
and [separate proof obligations](FOUNDATIONS.md#2-separate-proof-obligations).
[ACR-P01](../acr/ACR-P01.md) explores which architectural constraints can secure particular properties.
[ASA-H03](../asa/hypotheses/ASA-H03.md) asks how far architecture can compensate for uncertainty in agent skills.
Their research status remains unchanged.

The [scientific operating system concept](../../architecture/scientific-os/CONCEPT.md) applies this principle
to inquiry, the preservation of evidence and changes to the system itself.
