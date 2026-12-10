# Cancel take-off — plan

Written 2026-11-16, against commit `a0b14e8`.
Method: read row 12 of `research/out/ground-commands/REPORT.md` (lines 28, 60, 168), `PLAN-ui-console.md`, and in `crates/sim/src/`: `Phase` and the move step in `aircraft.rs` (lines 160-200, 470-570, 1040-1050), `conflict::on_runway` (`conflict.rs:173`) and the verb table in `radio.rs:32`. Nothing was run for this plan.
**Nothing below is implemented — this is the plan.** (Approved 2026-11-16 with the 80% cut-off.)

**Goal.** Give you a decision under pressure that twr lacks: an aircraft is rolling and the runway ahead is not safe, so you stop it. Today K starts a roll that nothing can stop (`REPORT.md:60`: "H is refused during roll. No clearance cancellation or rejected-takeoff behavior").

**Phraseology.** `HOLD POSITION, CANCEL TAKE-OFF I SAY AGAIN CANCEL TAKE-OFF` (ICAO, tagged `P: ICAO-STOP` in the report). Real pilots continue above V1, the speed past which a stop no longer fits the runway.

## Part A — findings, ranked

### A1 · MODEL GAP (high): a rolling aircraft accepts no verb

`Aircraft::takeoff` (`aircraft.rs:1043`) sets `TakeoffRoll` and the move step accelerates by `TAKEOFF_ACCEL_MDM` until `ROTATE_MDM_PER_TICK`, then `Airborne`. No verb is legal in `TakeoffRoll`; `radio::find` even drops a rolling aircraft from the composer ("rolling ... is not on the frequency", `radio.rs:56`). A runway incursion seen during a roll can only end as an incident.

**Fix:** H during `TakeoffRoll` is cancel take-off. It is the same key the phrase starts with ("HOLD POSITION, CANCEL..."), so no new key is learned, and H already means "stop" everywhere else. The radio table gains `('H', "CANCEL TAKEOFF")` beside `HOLD POSITION`, as X already carries two phrases.

### A2 · MODEL GAP (high): no rejected-roll behaviour

**Fix:** a new phase, `RejectedRoll(String)`: on the runway, braking at `LAND_DECEL_MDM` (40 mdm per tick², the landing brake) to a stop, where it stays in that phase until T (see A3). It is a new phase rather than `Landing` reused, because `Landing` turns into `Taxi` at an exit and counts as a landing in the score.

**The two numbers here are authored, not sourced.** The research has no V1 and no rejected-take-off brake rate (`REPORT.md` lists VR as a gap for every type).

| Constant | Proposal | Effect |
|---|---|---|
| `CANCEL_MAX_MDM_PER_TICK` (the V1 stand-in) | 80% of rotate speed, 30,000 mdm per tick | Above it H is refused: "IGO512 too fast to stop, continuing". At 2 m/s² this is about 600 ticks into a 750-tick roll |
| Brake | `LAND_DECEL_MDM`, reused | From the cut-off speed it stops in about 1,125 m (v²/2a), so a cancel at the cut-off still ends on the runway |

### A3 · DESIGN RISK (medium): where the stopped aircraft goes next

A rejected aircraft stops mid-runway, often mid-edge. It must count as occupying the runway, so the next arrival holds or goes around (commit `5546baf`), and you must be able to taxi it off. **Corrected 2026-11-16, before any build:** this line first said `on_runway` would find a stopped `Holding` aircraft through its route's runway span. It would not: a take-off run is all runway and has no hold-short span, which `conflict.rs:179` says in as many words. So the stopped aircraft stays in `RejectedRoll` (speed 0) until you give it T, and `on_runway` lists `RejectedRoll` beside `TakeoffRoll`. After T, the same gap applies to the stretch of runway it taxis along before turning off; step 1 tests it, and if it is missed, T from `RejectedRoll` sets the vacate point the way a landing's exit does (`exit.vacate_mdm`). Whether T can plan a route from a mid-edge `Holding` position is **unknown**: H mid-route stops mid-edge today, but its Enter continues the old route rather than planning a new one.

**Fix:** step 1 below tests both first, because if T cannot start mid-edge, the stop must snap forward to the next node, and that changes the stop distance.

### A4 · INCONSISTENCY (low): score

A cancel is your decision, not an incident and not a challenge. The departure's delay keeps running until it departs, which is the existing rule. **No new score row.** A cancel that prevents a runway conflict is visible because no incident happens.

## Part B — the build

1. **Probe first (the least certain part).** Write a sim test that rolls IGO512 and cancels at 50% of rotate speed. Then check three things: it stops on the runway, `on_runway` reports it, and T to a stand plans and moves. If T fails mid-edge, snap the stop to the next node ahead and say so in the README.
2. **Sim.** Add `Phase::RejectedRoll`, `Aircraft::cancel_takeoff` (H in `TakeoffRoll`), the cut-off constant with its reason, and braking in the move step. The phase holds at speed 0 until T. `on_runway` lists `RejectedRoll` with `TakeoffRoll`.
3. **Radio.** Add `('H', "CANCEL TAKEOFF")`; `find` keeps a rolling aircraft on the frequency while H is legal.
4. **Web.** The strip and panel show H as `Cancel take-off` during a roll, and the state reads `Rejected take-off · stopped at <m> m` after. The refusal above the cut-off is inline text, as every refusal is.
5. **Tests (Rust).** `c5_cancel.rs`: a cancel below the cut-off stops on the runway within the computed distance; above it is refused and the aircraft departs; a stopped aircraft holds the next arrival; T takes it off and L then K departs it; two runs with one seed match.
6. **Verify (browser).** `tools/verify_cancel.py`: H by key, the button, and `IGO512 CANCEL TAKEOFF` typed on the radio line, in both themes. Check the refusal text above the cut-off, and that there are no console errors.
7. **Docs.** Add an H row to the README controls table, the cut-off in the assumed-vs-solid table, a row in `tools/README.md`, and update `REPORT.md:168` and `PLAN-ui-console.md`.
8. **Run.** `cargo test --release --workspace`, `./build.sh`, then every `verify_*.py` once, in sequence.

**Handbook picks.** Look: no new look; the H button is an existing control. Motion: none; a cancel changes state at once, as conflicts and requests do (DESIGN.md motion contract). Interaction: the inline refusal (house rule), not a modal.

## Out of scope

- **`STOP IMMEDIATELY` for taxiing aircraft.** H already stops them.
- **Pilot-initiated rejects** (engine failure, a random challenge). They would be a new challenge type; this plan covers your cancel only.
- **Per-type V1 and brake rates.** They need the weight and type model planned for 1.1.
- **Cancelling before the roll** (cleared but not moving). K starts the roll on the same tick, so that state does not exist.
- **Commit and push.** Each needs your yes.

## Question that changes the work

**The cut-off (A2):** 80% of rotate speed, as proposed, or another fraction? Lower gives you less time to react and is closer to a real V1 for a long runway; higher is more forgiving.

## Built 2026-11-16

**H during a take-off roll cancels it below 117 kt; the aircraft brakes, stops on the runway, asks for T, and holds the runway until it has left it.** Not committed.

**Where the build differs from the plan, and why.**

| Change | Why |
|---|---|
| The stopped aircraft stays `RejectedRoll` at speed 0, not `Holding` | A3's correction: an all-runway route has no hold-short span, so `Holding` there would not count as on the runway |
| T from `RejectedRoll` marks the runway it stands on as already cleared, then sets an `exit` whose `vacate_mdm` is HOLD_SHORT_M past the last runway node | The first run stopped it at a hold line for 11R/29L 90 m short of the next runway node: the runway it was already on. A route that never leaves the runway is refused |
| `Monitor::on_rejected` drops the departure record on cancel | Found while building: `wake_wait` predicts a rolling leader's lift-off at roll + ROLL_TICKS, and records are pruned only after lift-off, so a cancelled roll held the next departure behind a wake that never came |
| A stopped `RejectedRoll` counts as waiting (delay) and requesting (Needs you) | Without it the aircraft accrued no delay and never reached Needs you, which contradicts A4 |
| The radio's `CANCEL TAKEOFF` is offered and parsed only while rolling, and `HOLD POSITION` is not offered while rolling | Both are H; to a taxiing aircraft CANCEL TAKEOFF would have been a plain hold. `u1_radio::every_offered_line_parses_to_its_verb` now expects the refusal for it |
| `REPORT.md` is left as written | It records what was missing on 2026-11-11; `PLAN-ui-console.md:169` records the build |

**Checked 2026-11-16.**

| Check | Result |
|---|---|
| `c5_cancel.rs`, 7 tests | 7/7. With `on_rejected` and the `on_runway` line both removed: 5/7, the stop-on-runway and phantom-wake tests fail. The landing-occupant test passed even then (inferred: the span test happens to cover that stop point), so the first test is the proof for `on_runway` |
| `cargo test --release --workspace` | **164 passed, 0 failed** in 24 result blocks. The first full run had 1 failure, `u1_radio::every_offered_line_parses_to_its_verb`, which sent CANCEL TAKEOFF to a non-rolling aircraft; fixed as in the table above |
| `verify_cancel.py` | 32/32 in both themes (first run 28/30: the script left focus in the radio field) |
| All 23 `verify_*.py`, once each, in sequence | **867 PASS, 0 FAIL**, every exit 0 |

**Not done.** Commit and push each need your yes. The cut-off and the brake rate stay authored until the 1.1 weight model.
