# twr verification scripts

Playwright scripts, one per slice, that drive `dist/index.html` with real
clicks and keys and print one PASS or FAIL line per check. Build the page
first with `./build.sh`. Each script takes a folder for its screenshots. Give
it a scratch folder, not the project:

```sh
python3 tools/verify_b6.py /tmp/twr-shots
```

| Script | Checks | Last run |
|---|---|---|
| `verify_b2.py` | map, pan and zoom, click-to-taxi; the preview equals the route | 29/29, 2026-11-15 |
| `verify_b3.py` | push, hold short, crossings, line-up, takeoff (Line up, Takeoff and Send taxi clearance by button); seed 7, pinned | 24/24, 2026-11-15 |
| `verify_b4.py` | each conflict type in both themes; the conflict panel under the map lists the pair once, selects it, and clears on H | 38/38, 2026-11-15 |
| `verify_b5.py` | arrival from final to stand, go-arounds, R5 | 40/40, 2026-11-15 |
| `verify_b6.py` | modes, seed replay, traffic, shut-down, the Surge climb at 4:00, bar layout | 34/34 after the Surge check moved to 4:00 (first run: 24 PASS, 1 FAIL, then a crash on the result dialog), 2026-11-15 |
| `verify_b7.py` | score panel, result dialog, End shift, bests as a rate, v1 -> v2 -> v3 storage, bad entries dropped on load | 27/27 after the shift moved to seed 1 (first run: 6 PASS, 4 FAIL, then a crash), 2026-11-15 |
| `verify_b9.py` | wind and flow, east flow end to end, fresh and seeded profiles, both themes at 1500/1920, reduced motion, no alert/confirm | 21/21, 2026-11-15 |
| `verify_a1.py` | true-scale silhouettes: A20N 35.8 m on screen, a widebody at its span, the 14 px floor, tail click, hit slop on 20 seeds | 8/8, 2026-11-15 |
| `verify_ux1.py` | Practice strips clear (departed, parked arrival), verb buttons, S push-and-taxi, request flash, reduced motion | 28/28, 2026-11-15 |
| `verify_r1.py` | R1 shell fixes: zoom while paused, keys after a seed and Enter, second finger, pixel-ratio refit, first-paint theme, resize redraw, strip revision, press spring and hit areas. Its optional argument is a **page path**, not a shots folder: run it with none | 16/16, 2026-11-15 |
| `verify_c1.py` | strip bays (runs with the Needs you box switched off by `body[data-noattn]`; Parked is bay 4): header counts, a departure walks Pushback to Runway, an arrival Landings to Ground, nearest threshold first, fold. Reads a strip's bay from the header above it in its column (the 2×2 since PLAN-ui-console step 2) | 22/22, 2026-11-15 |
| `verify_c2.py` | pushback tail picker: keys, Enter, Esc, digit keys, no U-turn after the push | 17/17, 2026-11-15 |
| `verify_c4.py` | runway picker: hidden in Practice, toggles, the last-of-a-kind refusal, a waiting direction switch, the tailwind refusal | 22/22, 2026-11-15 |
| `verify_ui1.py` | radio line by real key presses, both themes at 1500 and 1920; every visible control 44 px tall. Needs the shots folder | 18/18, 2026-11-15 |
| `verify_ui2.py` | PLAN-ui-console step 2: the selected-aircraft and conflict panel under the map. Map, panel and radio line stack with no gap; the panel's verbs work; the canvas and the selected strip keep their height. Needs the shots folder | 23/23, 2026-11-15 |
| `verify_ui3.py` | step 3 tokens: selection by inversion, sans prose and mono codes, no mixed-case text under 12 px, hairline contrast, the red alarm bar on screen over a request tint (pixel test). Both themes, 1500 and 1920 | 38/38, 2026-11-15 |
| `verify_ui4.py` | step 4 motion: the 215 ms state spring, the 8 px review rise that turns back mid-entrance, no `@keyframes`, everything snaps under reduced motion. The turn-back check runs the dialog at 10x its duration with the sampler started before Esc; at 215 ms the read raced the reversal. The shots folder is unused | 17/17 on 3 runs, 2026-11-15 |
| `verify_ui5.py` | 2026-11-11 additions: IGO512 on stand is Parked, the card writes `A20N · code C · wake M`, a free lined-up card enters Needs you green, turns yellow after 16 s and red after 41 s, flashes (steady under reduced motion), K by button sends it away, a landed arrival's stand note counts free stands, dark hairline, runway line and dim text contrast | 29/29, 2026-11-15 |
| `verify_c3.py` | C3 ground verbs by real key, button, map click and radio line: hold at a marked point, give way to a clicked aircraft, continue, slower, faster, expedite, cross if clear, backtrack. Written by Codex (`gpt-6-astra`) and never run by it | 286/286, 2026-11-15 |
| `verify_radio2.py` | typed routes on the radio line by real typing and clicking: `TAXI TO` offers STAND and RUNWAY, clicked words build `IGO512 TAXI TO RUNWAY 29R`, Send sends it, unknown stand and taxiway are refused by name, typed `VIA Y6` sends, `CROSS RUNWAY` sends X only for the runway held short of | 18/18, 2026-11-15 |
| `verify_lvp.py` | PLAN-lvp.md step 8: the Practice LVP toggle by click, the LSA outline found by canvas diff and its contrast in both themes at 1500 and 1920, the `lsa` scenario (strip note `LSA: IGO713`, no request, withheld C goes around as `LSA occupied` with 0 incidents, C still works and gives one LSA incident), seeded v2 bests kept | 23/23, 2026-11-15 |
| `verify_depth.py` | PLAN-ui-depth: controls carry a 3 px ink border and a 5 px hard ink shadow in both themes at 1500 and 1920; a press travels 5 px and drops the shadow, 0 px under reduced motion; disabled End shift, bay boxes, bay headers and strips stay flat; pressed runway toggles sit flat; the result title is mixed case. Screenshots of Practice, a Peak shift at 40 aircraft and its result | 57/57, 2026-11-15, first run after the toggle fix (the first version, without the toggle check, 55/55) |
| `verify_cancel.py` | PLAN-cancel-takeoff: the `threshold` scenario, both themes. During the roll the hint and button read cancel take-off; H by key, the button and `IGO512 CANCEL TAKEOFF` typed on the radio line each cancel (the radio offers CANCEL, not HOLD, while rolling); it brakes, stops on the runway and offers T; above the cut-off H is refused inline and the roll goes on | 32/32, 2026-11-16 (first run 28/30: the script left focus in the radio field, so K typed a letter) |
| `perf_80.py` | frame time with 80+ aircraft, parked and with 62 pushing at once, real GPU; fills an idle Peak to 80 (an idle Surge now ends on its third strike); prints INVALID if the shift ends mid-timing or the fill stops short of 80. Optional argument: a page path. The `-lvp` states run Surge seed 58, which draws LVP, so the LSA outline is drawn; a different world from seed 1 | 2026-11-16 A/B against the pre-restyle page, A B A B, load 1.4 rising to 3 to 7.5: medians overlap in 7 of 8 states, moving-lvp about 1.3 ms higher on the new page in both pairs (unconfirmed; table in PLAN-ui-depth.md). First repaired run, Peak, **load 5.6 to 8.2, unconfirmed**: `app.frame` median: parked 4.40 / 3.90 ms at 1500 / 1920, 5.80 at dpr 2; moving 5.10 / 8.50; parked-lvp 4.00 / 4.80; moving-lvp 23.30 (rAF median 66.6, 7 incidents). Before the repair (Surge): all 8 states INVALID at 4 to 7 aircraft. Earlier: 2026-11-11, `app.frame` median: parked 4.50 / 4.40 ms at 1500 / 1920, moving 5.10 / 5.05; with the outline, parked 4.50 / 4.20, moving (70 pushing) 5.00; 0 incidents, 0 page errors. Load average 2.2 before, 5.2 after: one run, noise-sized gaps  |

`verify_b2.py` draws a fresh seed each load, so its check count varies a little
from run to run. `verify_b3.py` pins seed 7 (see below).

**Since PLAN-ui-console step 2 (2026-11-10),** the selected aircraft's hint, verbs, via and notice are in `#sel` under the map (`#sel-hint`, `#sel-verbs`, `#sel-via`, `#sel-notice`), not on the strip. `#sel` carries `data-i`, the selected strip's index. The `text(k, i)` helpers in b4 and b5, and `keys(pg, i)` in ux1, read these as empty unless strip `i` is selected, which matches what the strip used to show.

**Since step 4 (2026-11-10),** strip selection, runway toggles and the result dialog move on a 215 ms spring. A script that reads a colour or a visibility right after a click reads a value on the way. b4 (wake note colour), b7 (Esc closes the dialog) and ui3 wait 300 ms first; a new check that reads a styled state after a click needs the same wait.

**Known flake in `verify_b3.py`:** "P opens the tail picker" fails when the random seed puts IGO512 on a stand with no taxilane to push along (seen on C31L and A10R). P then pushes at once, which is `start_push` in `crates/web/src/lib.rs` doing what it says. The rest of the script passes. **Fixed 2026-11-10:** b3 now loads `?seed=7`, which puts IGO512 on a stand with a tail choice; 21/21. Seed 1 still shows the old failure, 17 of 18.
