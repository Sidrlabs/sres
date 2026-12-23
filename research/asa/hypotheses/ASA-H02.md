# ASA-H02 — Propagation of uncertainty into system behavior

- Version: 0.1 (2026-12-20)
- Type: formal / empirical research hypothesis
- Scientific status: proposed
- Parent hypothesis: [ASA-H00](ASA-H00.md) (unifying research hypothesis; this record retains independent evaluation)
- Governance status: registered for owner and reviewer consideration; execution not authorized
- Origin: owner discussion on information uncertainty, physical effects and stability; AI-assisted formulation
- Dependencies: [shared definitions](README.md); S04–S09 in [sources](SOURCES.md); ASA-Q03/Q05; [ASA-H01](ASA-H01.md)
- Evidence: elementary illustrative derivation; no empirical validation or general theorem

## Hypothesis

In a declared class of agent-mediated systems with causal paths from uncertain input or intermediate claims to consequential actions, insufficiently constrained action selection can transmit and, under specified feedback or coupling conditions, amplify uncertainty or error in downstream system states. Shared dependencies or correlated agent errors can increase tail risk relative to appropriately matched independent-error cases. The magnitude and direction of the effect depend on the transition dynamics, information-action channel and controls.

This includes digital systems created by humans and, where commands have a physical realization, cyber-physical systems. It is not a claim that uncertainty affects matter without a physical causal mechanism, that uncertainty always grows, or that variability alone means instability.

## Candidate model and elementary example

Let X_t be a system state, O_t observations, B_t an agent's epistemic/intermediate state, U_t an action selected from a policy conditioned on available history, and W_t a physical or operational disturbance:

$$
U_t\sim\pi(\cdot\mid O_{0:t},B_t),\qquad X_{t+1}=f(X_t,U_t,W_t).
$$

For the scalar illustrative case with fixed coefficients a,b, no disturbance, finite conditional second moment, and X_t=x fixed, X_{t+1}=a x+b U_t implies directly

$$
\operatorname{Var}(X_{t+1}\mid X_t=x)
=b^2\operatorname{Var}(U_t\mid X_t=x).
$$

This shows causal transmission at the action-to-state interface when b is nonzero; it does not prove that an uncertain observation produces variable actions, or that all systems amplify uncertainty. A constant or robust policy may suppress transmission. In this model one-step variance gain exceeds one only when the relevant scaled gain is greater than one; units must be normalized before comparing variances.

For correlated additive errors e_i, the variance of their sum includes twice the sum of pairwise covariances. Positive covariance can defeat the diversification expected from independent errors; cancellation, clipping and corrective feedback can reverse this. A deterministic but biased policy can produce zero variance and still violate a safety property.

## Proposed operationalization

Use simulated or finite-state benign systems with known transition laws, specified safe sets and bounded inputs (no deployment). Predeclare a perturbation model for missing, noisy or systematically incorrect evidence; compare fixed accurate inputs, independent perturbations, matched-marginal correlated perturbations and controls with grounding/guarded transitions. Separate model-based inference errors from externally injected disturbances and actuators. Include stable negative-feedback and saturating systems as counterexamples to universal amplification.

Metrics: conditional action/state dispersion in declared units; independent state-estimation error; trajectory deviation or contraction under a declared norm; invariant-violation probability, time to recovery and tail loss over a fixed horizon; report worst-case safety separately from averages. Measure causal effects by controlled interventions on evidence/claim channels with matched disturbances and policies. Record sensitivity to feedback gain, topology, coupling, shared evidence and horizon. Repeated samples within one trajectory are not independent experimental units.

## Disconfirmation and limits

For the frozen amplification regime and thresholds, reject or narrow the prediction if the intervention causes no increased downstream error/violation risk or if matched robust control absorbs the perturbation. Countermodels include constant actions, noncoupled states, exact correction, canceling errors and stable filters. Correlation alone is not proof of harm; it may correlate correct results. Unobservable states, unidentified confounders and misspecified dynamics can invalidate causal inference.

Thermodynamic link remains a distinct question. Physical information processing and feedback can affect thermodynamic quantities under specified conditions (S05–S07); neither the scalar variance identity nor a multi-agent cascade implies a universal relation between semantic uncertainty and thermodynamic entropy. A proposed physical experiment would require its own physical model, observables, boundary conditions, energy/information accounting, and independent approval.
