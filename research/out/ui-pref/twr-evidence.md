# twr decision evidence

**[observed] A — Tower console is the recorded choice; the requested files contain no raw approval transcript.** PLAN-ui-console.md:53 says “B and C. You chose A.” Its dated handoff (:57, 2026-11-10) records “Approved 21:43: Part B, drop the pulse (A5), build the Rust export (A2).” (:59). “Stated” below means an explicit decision recorded by a prior assistant, not a verbatim user utterance. Paths are relative to /home/talon/SyncedWork/Claude/twr/; line numbers are from the 2026-11-11 read.

## Decisions, strongest first

| Decision | Exact source passage | File and lines | Date carried by source | Confidence and limit |
|---|---|---|---|---|
| Choose A over B and C for this game | “B and C. You chose A.” | PLAN-ui-console.md:53 | 2026-11-10 (:2, :57) | stated — recorded decision; not proof that cream or drafting is disliked globally |
| Approve port, remove pulse, build legal-token export | “Approved 21:43: Part B, drop the pulse (A5), build the Rust export (A2).” | PLAN-ui-console.md:59 | 2026-11-10 21:43 IST | stated — includes steps 1–5 at :44–48 except later A6 reversal |
| Drop native strip buttons | “Dropped, 22:20.” / “Enter is the global” / “You chose to drop it: each verb button shows its key, and the radio line is the typed path” | PLAN-ui-console.md:68 | 2026-11-10 22:20 IST | stated — nested verb buttons and Enter sending were the recorded reasons; verbs later moved outside strips |
| Retain visible click paths beside keys | “no Line up or Takeoff button” / “buttons on the selected strip, one per verb it accepts now, pressing the same key; hit 44 px, drawn 28 px” | PLAN-twr.md:1788 | 2026-11-07 (:1782) | stated — reported problem; observed — recorded fix. Does not establish pointer preference overall |
| Previously request pulse, then remove it | “requests should flash on the card” / “the card pulses and says what it asks” | PLAN-twr.md:1790 | 2026-11-07 | stated — reported request, superseded by PLAN-ui-console.md:59 on 2026-11-10 |
| Choose 2D top-down aircraft | “Models: **2D top-down silhouettes**.” / “M1–A2 **approved**.” | PLAN-twr.md:1641–1642 | 2026-11-07 (:1639) | stated — recorded decision for this game |
| Keep four phase bays | “C1–C4 approved 2026-11-07: four bays” | PLAN-twr.md:1676 | 2026-11-07 | stated — A port later changes arrangement |
| Show caused delay in game minutes | “Approved 2026-11-07: delay in game minutes” | PLAN-twr.md:1002–1003 | 2026-11-07 | stated — recorded approval |
| Remove unexplained blank bands and obstructing controls | “The user's 1920 px screenshot review found defects outside the previous assertions.” / “C has a blank band above Clearance and a gap below its strips” / “Map controls cover B's 11R label” | research/out/ui-design/DESIGN.md:101, :105–106 | 2026-11-10 (:105–106) | stated — recorded review; screenshots not opened in this task |
| Keep 66% map/context and 34% rack | “grid-template-columns: minmax(0, 66fr) minmax(0, 34fr)” | web/shell.html:127 | port dated 2026-11-10 at PLAN-ui-console.md:69 | observed — code, no browser run |
| Keep selection context stable | “--ctx-h: 184px” / “resize the canvas every time a hint or a verb row changed length” | web/shell.html:124–126 | port dated 2026-11-10 at PLAN-ui-console.md:70 | observed — code and authored reason; exact height untested as preference |
| Keep 2×2 bays and empty labels | “grid-template-columns: repeat(2, minmax(0, 1fr))” / “an empty bay keeps its header and its 0” | web/shell.html:186, :199–200 | port dated 2026-11-10 at PLAN-ui-console.md:69 | observed — reverses old hide-empty policy, PLAN-twr.md:1943 |
| Separate prose from operational mono | “mono for callsigns, numbers, labels, keys and every control; sans for the prose in between (states, hints, notes)” | web/shell.html:315–320 | port dated 2026-11-10 at PLAN-ui-console.md:71 | observed — code; not rejection of serif titles elsewhere |
| Use hairline rows and inversion | “border-top: 1px solid var(--hair)” / “.strip.sel { background: var(--fg); color: var(--bg); }” | web/shell.html:156, :163 | port dated 2026-11-10 at PLAN-ui-console.md:71 | observed — Nothing OS Classic adaptation; weak sourcing noted at :31–32 |
| Reserve red for conflict/incident | “red reserved for conflicts and incidents” | web/shell.html:31–32 | port dated 2026-11-10 at PLAN-ui-console.md:64, :71 | observed — neutral failure banner :108–114; comment saying conflict only is narrower than actual incident use |
| Use 44 px drawn controls | “height: 44px” / “every control is drawn 44 px tall” | web/shell.html:92, :98–99; selects :195, radio :307 | approval 2026-11-10 at PLAN-ui-console.md:59, built :63 | observed — source dimensions only |
| Use reversible short motion, no loop | “Settles in 215 ms.” / “Conflicts, requests and numbers still change at once” / “no looping pulse” | web/shell.html:85–90, :220–223 | port dated 2026-11-10 at PLAN-ui-console.md:72 | observed — no evidence 215 ms won a taste comparison |
| Retain both themes and system default | “Saved choice first, else the system's.” | web/shell.html:20–27 | R1 dated 2026-11-07 at PLAN-twr.md:1815, :1871 | observed — not a universal dark-theme preference |
| Retain separate raw score measures | “Each measure is its own label-and-value pair; none is ever summed.” | web/shell.html:235–239; PLAN-twr.md:1007–1008 | score 2026-11-07; header port 2026-11-10 | observed — transparency implemented, no measured performance benefit |

## Catalogue mappings supported by twr

**[observed] The port adopts a subset of A, not its entire interaction ledger.** PLAN-ui-console.md:50 says “None of a.html's fixture, schematic airfield or demo grammar moves into the shell”; :35–36 explicitly retain the automation title skip and exclude Undo on sent clearances.

| Catalogue reference | Status within twr | Evidence and limit |
|---|---|---|
| Nothing OS Classic look — resolve exact catalogue ID in main inventory | chosen, adapted | DESIGN.md:17 says spring, Undo and 44 px requirements override Classic exceptions; PLAN-ui-console.md:46, :71 adopt tokens; production Undo excluded at :36 |
| Quiet neobrutalism / cream family, B | rejected as this complete direction; constituent looks not independently rejected | DESIGN.md:27–33; PLAN-ui-console.md:53. Suitability reasons in DESIGN.md:11 are assistant judgements, not the user's quoted reason |
| Technical drafting / Porcelain & petrol, C | rejected as this complete direction; constituent looks not independently rejected | DESIGN.md:37–43; PLAN-ui-console.md:53. Trade-offs at DESIGN.md:10 are assistant judgements |
| spec-toggle | chosen as vocabulary, adapted to inversion | DESIGN.md:21; shell state spring at :165, :211, :246 |
| spec-slide | chosen, 8 px result reveal | DESIGN.md:21; shell :253–264 |
| spec-press | chosen, 118 ms press spring; B's 2 px shadow press not ported | shell :78–96; B described at DESIGN.md:31 |
| command-menu | chosen, persistent legal-token radio rather than fuzzy popup | DESIGN.md:52–54; shell :676–721 calls app.complete and app.send_line; grammar limits PLAN-ui-console.md:74 |
| hit-slop | chosen as selection and large-control principle | PLAN-twr.md:1774: “Hit slop is 22 px beyond the drawn shape”; shell :98–99 draws 44 px controls |
| tabular-numbers | chosen | shell :70, :159, :233, :267; PLAN-twr.md:1075–1076 |
| interruptible-animations | chosen for reversible CSS/dialog motion; production camera needs Rust inspection | shell :78–90, :253–264; DESIGN.md:68 says CSS transitions do not retain velocity |
| predictive-back | chosen for desktop Esc closing result top layer; mobile back untested | PLAN-twr.md:1068–1076; DESIGN.md:60 |
| balanced-headers | chosen on result heading; no comparative preference evidence | shell :265 has text-wrap: balance; DESIGN.md:62 |
| continuous-corners | chosen as progressive enhancement | shell :100–105 uses @supports; not rendered here |
| undo-toasts | chosen in prototypes; production clearance undo explicitly not adopted | DESIGN.md:55, :61; PLAN-ui-console.md:36: “A clearance in a sim is not obviously undoable.” Do not label all Undo feedback rejected |

**[observed] DESIGN.md above means research/out/ui-design/DESIGN.md; shell means web/shell.html.** These shorthand paths refer to the passages printed in this pass, not browser-rendered behaviour.

## Contradictions and gaps

**[observed] Looping requests changed from requested to removed in 3 days.** PLAN-twr.md:1790 records “requests should flash on the card” on 2026-11-07; PLAN-ui-console.md:59 approves dropping it on 2026-11-10. DESIGN.md:79 gives a motion-contract reason; no raw user rationale establishes whether repetition, distraction, or consistency drove it.

**[observed] Keyboard-native strips lost to command-key safety.** PLAN-ui-console.md:68 records the trade-off; shell :753 still sets verb buttons to tabIndex = -1. Its historical nested-button reason no longer describes selected-context markup after the move at PLAN-ui-console.md:70. This is a candidate for a new decision, not proof the user dislikes keyboard access.

**[observed] The title-screen decision reversed.** PLAN-twr.md:1232–1233 drops it because “Adding one would be a screen with nothing else on it”; :2009 records “F2 is reversed: there is a title screen” on 2026-11-10. PLAN-ui-console.md:35 keeps the automation skip because removing it would break 14 verify scripts. No user reason for the reversal is quoted.

**[observed] Some empty space has a stated function.** PLAN-ui-console.md:124 records a 184 px context row using about 130 px for a Practice aircraft, reserving room for picker/notice content so the canvas never resizes. DESIGN.md:106 treats C's unexplained blank band as a defect. Infer a distinction between functional reservation and accidental gaps, not a ban on unused pixels.

**[inferred] A's selection establishes a task-specific console preference, not a win for each component.** A bundles look, layout, motion and input (DESIGN.md:17–23); B and C alter several variables (:27–43). Single-variable probes are needed before assigning the win to black/white, hairlines, density or input placement alone.

**[observed] The earlier UI report is research, not the user's taste.** research/out/ui/REPORT.md:9 calls urgency-first preference “unverified”; :11 calls KLM timings estimates; :55 calls separate scores “not a universal preference claim.” research/out/ui/wireframes.md:3 says “Fixed regions are not style recommendations.” Do not promote recommendations to user choices.

## Verification limits

**[observed] This pass inspected plans, CSS, markup and relevant handlers; no browser, game, git, cargo, photo, data export or screenshot was opened.** Historical pass counts are recorded evidence, not new validation. Prototype fixtures and grammar have explicit limits at DESIGN.md:5 and :13. The mockup source contains shared CSS for all three directions; the body class selects the active layout.
