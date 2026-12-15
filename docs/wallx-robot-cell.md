# Wall-X robot cell — physical inspection lane

Plan for using the [X2 Wall-X API](https://x2robot.com/en/docs/quantax1pro/v1/model-development/wallx-api/api-usage-instruction) to turn SolderSight's inspection decision into bounded physical handling. This is a **strategy gate**, not an implementation commitment: there is no Wall-X API key, supported robot cell, or live integration in this repository yet.

## Recommendation

SolderSight is the strongest portfolio candidate for Wall-X because it already owns the hard part of the loop: **reference-diff inspection, corrections, policy verification, and an auditable decision**. Wall-X adds the missing actuation layer after that decision — moving a board to the correct tray or inspection position — without changing what SolderSight is.

The wedge is **inspection-cell handling**, not autonomous electronics repair.

```text
board → triage → policy gate → bounded handling task → Wall-X
      → trajectory safety gate → supported-arm executor → audit ledger
```

## What Wall-X is — and is not

Wall-X is a hosted vision-language-action inference service. It accepts a task instruction, synchronized JPEG observations, and the robot's current end-effector state, then returns future end-effector trajectories.

Documented API shape:

- WebSocket endpoint: `wss://maas-api.x2robot.com/v1/vla/wallx`
- Auth: `WALLX_API_KEY` bearer credential, requested by email from `wallxapi@x2robot.com`
- Input: instruction, front/wrist JPEG images, absolute end-effector position, `rotation_rpy`, and gripper state
- Output: 32-frame action chunks with end-effector position, `rotation_rpy`, and gripper values
- RTC mode: successive chunks can be stitched while a prior chunk is still executing
- Listed embodiments: `quanta_x1_pro`, `teletwin_desktop`, `yam`, `agilex`, and `franka`

Wall-X does **not** provide generic motor control, PCB-domain judgment, force control, calibration, collision guarantees, or SO-101 support. Local code remains responsible for robot state, inverse/forward kinematics, trajectory validation, execution, emergency stop behavior, and audit evidence.

## Product boundary

Keep the existing SolderSight stack authoritative:

1. **Inspection owns the decision.** `inspection.py`, `/triage`, `/corrections`, `/verify/*`, and the recorded ledgers decide whether a board is `pass`, `rework`, `scrap`, or `review`.
2. **Wall-X owns no quality judgment.** It only attempts a physical task selected after the inspection decision.
3. **The robot lane is optional.** SolderSight must remain fully useful with no robot connected — the same fail-silent posture used by Niggleometer's coach station.
4. **The first tasks are handling, not repair.** No soldering, desoldering, probing, powered tools, or precision rework until the basic cell is safe and measured.

Initial task vocabulary should stay small and explicit:

- `place the inspected board in the pass tray`
- `place the inspected board in the rework tray`
- `place the inspected board in the scrap bin`
- `move the board under the inspection camera`
- `return the board to the operator`

No free-form robot instructions in the first version.

## Lessons imported from adjacent projects

### From Niggleometer / coach station

Niggleometer already has the right product rule: the robot is a subscriber, not the product's single point of failure. Its staged order — scripted primitives first, simulation before hardware, live only behind explicit confirmation — applies directly here.

Borrowed rules:

- The app must work with the robot offline.
- Deterministic movement primitives precede learned policies.
- A live move requires explicit operator confirmation and a physical dead-man.
- Do not build a separate robot product; keep the robot inside the existing inspection workflow.

### From `cyberwave-edge-so101`

The SO-101 work supplies the safety vocabulary and the cautionary incident: position commands alone are not enough when a trajectory reaches a hard stop or stalls a servo. Its documented layers — bounded calibration, relative target limits, kinematic validation, load/current/temperature observability, thermal shutdown, and first-motion verification — are the minimum standard for any learned trajectory.

Borrowed rules:

- Never execute an unbounded trajectory from a remote model.
- Reject stale state, malformed actions, out-of-range grippers, and workspace violations before motion.
- Track commanded-vs-observed motion and stop on a stall signature.
- Treat current/load/temperature/status telemetry as execution gates, not dashboard extras.
- A first-motion check must be a tiny, visually confirmed move before any streamed trajectory.

### From Control Tower

Control Tower contributes the evaluation posture: treat Wall-X as an untrusted policy whose trajectories must be monitored, scored, and attacked before they are allowed near hardware.

Borrowed rules:

- Keep honest and adversarial tests separate.
- Evaluate the action trajectory, not just the final task outcome.
- Test perturbations: stale frames, moved trays, wrong initial state, lighting shifts, ambiguous instructions, dropped WebSocket responses, and mid-run interruption.
- Preserve replayable logs for every observation, request, response, gate decision, and execution result.
- A polished demo is not evidence of control; measure blocked trajectories and intervention rates.

### From Clawdy

Clawdy's useful lesson is contract discipline: freeze the observation schema, legal action vocabulary, timing budget, and deterministic failure behavior before evaluation. For SolderSight, that means no expanding robot commands until the first bounded vocabulary is measured.

### From SolderSight itself

The Sapling gate already proves the value of an independent check. The same pattern applies twice:

- **Board gate:** can this board ship?
- **Motion gate:** is this trajectory allowed to execute?

They are separate gates and neither can substitute for the other.

## Proposed architecture

```text
SolderSight backend
  ├─ inspection + corrections + Sapling policy gate
  ├─ robot_task_planner
  │    └─ maps final disposition to one bounded handling task
  ├─ wallx_observation_adapter
  │    └─ cameras + robot EE state → Wall-X request
  ├─ wallx_client
  │    └─ WebSocket / msgpack inference call
  ├─ trajectory_gate
  │    └─ validates returned action chunk before execution
  ├─ robot_executor
  │    └─ supported-arm controller; simulation first
  └─ execution_ledger
       └─ request/response/gate/operator/result evidence
```

`robot_task_planner` should never let the vision model or Wall-X invent destinations. It maps the verified disposition to a fixed task and fixed fixture ID. The trajectory gate runs before every action chunk, including each RTC continuation.

## Minimum trajectory-gate checks

Before any action chunk reaches an executor:

- request `embodiment` is echoed exactly;
- response has the expected arm(s), frame count, finite values, and gripper bounds;
- image and robot-state timestamps are fresh enough for the selected mode;
- per-frame position deltas stay inside the configured speed/step envelope;
- every EE pose stays inside a declared workspace cuboid and outside exclusion zones;
- orientation changes stay below a configured angular step;
- trajectory continuity is consistent with the previous unexecuted chunk in RTC mode;
- target tray/fixture identity is still current and unblocked;
- network latency, reconnects, and dropped responses trigger a safe stop rather than blind continuation.

The gate should return `ALLOW`, `REVIEW`, or `STOP`, with the rule that failed. `REVIEW` routes to an operator; `STOP` freezes execution and records evidence.

## Hardware boundary

Start with a Wall-X-listed embodiment in simulation. `franka` is the simplest documented single-arm shape; `agilex` is the closest documented dual-arm option.

Do **not** present the SO-101 as `franka` to reuse the API output. The embodiments differ in morphology, workspace, gripper semantics, and action normalization. If SO-101 support matters, ask X2 whether a custom embodiment is supported before designing the adapter. An SO-101 path would need joint→EE forward kinematics, Wall-X EE→joint inverse kinematics, workspace retargeting, camera calibration, and the Cyberwave safety stack before any live move.

## MVP evidence loop

The first credible demo is deliberately boring:

1. Put a known test board on a marked fixture.
2. Run the existing reference-diff triage.
3. Get a `rework` decision and a Sapling `BLOCK`/review result.
4. Select the fixed task `place the inspected board in the rework tray`.
5. Request a Wall-X trajectory in simulation.
6. Show the trajectory gate evaluating every returned frame.
7. Execute only after the gate returns `ALLOW`.
8. Record inspection decision, task, trajectory hash, gate result, execution result, and operator interventions.

That proves the product claim — **the inspection verdict drives a safe physical routing action** — without claiming autonomous repair.

## Safety and operational envelope

Minimum live-cell rules before hardware:

- operator within reach of a physical e-stop;
- no people inside the sweep zone during execution;
- declared workspace and exclusion zones;
- fixed board fixture and tray geometry;
- non-damaging gripper inserts and a verified board mass limit;
- ESD-safe fixture, gripper contact surfaces, and handling procedure;
- conservative speed, step, and acceleration caps;
- first-motion check on every new configuration;
- stall/current/load/temperature aborts where the selected arm exposes telemetry;
- safe stop on WebSocket disconnect, stale observation, or gate failure;
- no powered tools attached to the arm.

Wall-X latency and cloud connectivity are part of the safety case. If the network cannot sustain the required control cadence, use it for higher-level task generation in simulation or stay on deterministic local primitives.

## Evaluation metrics

Track these separately from board-inspection metrics:

- task success rate by instruction and fixture;
- blocked trajectories by gate rule;
- operator interventions and aborts;
- trajectory violations prevented;
- observed-vs-commanded divergence;
- action latency and RTC chunk continuity;
- retry rate after dropped/stale observations;
- boards routed to the wrong destination;
- time added per inspection decision.

Do not pool robot-handling success with classification accuracy. A board can be correctly inspected and still mishandled; report both.

## Rollout order

| Phase | Goal | Exit signal |
|---|---|---|
| 0. Contract | Freeze task vocabulary, embodiment, workspace, gate schema, and audit fields | Written contract + test fixtures; no motion |
| 1. Simulation | Run Wall-X on a listed embodiment in X2/LIBERO-style simulation | Repeatable handling task + gate evidence |
| 2. Fixture rehearsal | Use a supported arm with lightweight stand-in objects | First-motion pass, e-stop pass, bounded trajectories |
| 3. Inspection cell | Route boards after verified dispositions | Multiple successful runs with measured interventions |
| 4. Pilot | Try the cell in a real inspection workflow | Operator keeps it enabled because it saves handling/review time |

Do not move from simulation to hardware until the API key, embodiment, camera geometry, robot-state source, executor, and abort path are all verified.

## What not to build yet

- autonomous soldering, desoldering, probing, or powered rework;
- SO-101 control through a `franka` embodiment alias;
- a custom VLA model or downloaded checkpoints;
- a second inspection model driven by Wall-X;
- conveyor, MES, or factory-network integration;
- a separate robotics dashboard disconnected from the existing SolderSight audit trail;
- live execution behind a remote inference call without a local trajectory gate and dead-man.

## Open questions for X2

- Are custom embodiments supported, or only the documented list?
- Which simulation platform and camera/state adapters are recommended for `franka` and `agilex`?
- What latency and throughput limits apply to the hosted API?
- Is there a recommended safe-stop behavior when RTC continuity breaks?
- Are there canonical tasks for pick/place sorting that match the Wall-X training distribution?
- Does the service expose confidence, uncertainty, or failure metadata beyond `error` responses?

## Immediate next step

Request a Wall-X API key for a **simulation** environment and a listed embodiment. While waiting, implement only the offline contract: task schema, observation schema, trajectory-gate fixtures, and audit-ledger format. No motor writes.
