# UI preference research — continuation notes

**REPORT.md was saved before these notes; validation follows this save.** [observed] This continuation resumes the interrupted task using the seven existing artifacts named in the request. [REPORT.md](REPORT.md) contains six numbered sections, the saved catalogue mapping, ten axes, contradictions, seven bounded proposals and inline limits. The original brief is `/tmp/claude-1000/-home-talon-SyncedWork-Claude-twr/79b2d67c-e998-47ae-a1d7-0f2c889fdb95/scratchpad/codex/uipref.md`.

## What was checked

| Check | Evidence and result | Confidence / limit |
|---|---|---|
| Scope and voice | Read the original brief, root CLAUDE.md and md/Agents.md “How I sound”; edits stay in research/out/ui-pref/ | observed — continuation activity; no git or cargo command |
| Saved twr decisions | Reused twr-evidence.md: “You chose A”, “drop the pulse”, Enter trade-off, shell allocation and source passages | observed — evidence reuse; primary source files were not reread |
| Other built projects | Reused built-evidence.md for Helth, Bob, Stonks, Soya, speedcubing, Logi and TD | observed — seven project groups in the saved record; retained code is not a preference vote |
| Catalogue coverage | Reused catalogue-inventory.md, including every saved mapping in REPORT.md §2 | observed — 21 main looks, 8 field-guide directions, 32 motion specimens and 18 interaction cards; extra palettes and reference groups retained |
| Probe source | Inspected build_probe.py, probe.html, probe-script.js and validate_probe.py; compared the builder's JavaScript handler template with the embedded HTML script after normalizing PAIRS data | observed — handler template matched; the previously extracted probe-script.js differed from current HTML |
| Probe design | PAIRS contains 18 comparisons across ten axes, three motion pairs p11–13 and interaction examples p14–18; each has A/B/Neither/Can't tell | observed — source structure, not executed interactions; p15 tests visible boundaries, not unequal hit targets; p18 tests shortcut hints, not input-method preference |
| Stored answers and results | Source uses `twr.uipref.v1`, integer `schemaVersion: 1`, guarded storage access, reset Undo, JSON export and separate answered/decisive counts | observed — source only; no existing browser state or response export was accessed |
| Generator consistency | No probe defect requiring an HTML or builder change was established in this continuation | observed — no rebuild was needed; validator refreshes the stale extracted script from current HTML |

**The two preliminary source comparisons printed:** [observed] These compare strings, not browser behaviour; the second line describes the extracted script before the final validator refresh.

```text
Builder handler template matches HTML: True
Saved extracted script matches HTML: False
```

## What was not run or reread

| Omission | Reason and resulting limit |
|---|---|
| Browser or Chromium | [observed] The brief says Chromium cannot launch in this sandbox. No visual, keyboard-flow, screen-reader, touch, persistence or download pass is claimed. |
| Game, cargo, git, build of twr | [observed] Outside this task's permitted scope; no runtime conclusion about shell.html or Rust is newly verified. |
| New broad research or network | [observed] The continuation request requires reuse. Original primary-file reading was not repeated; source references retain the prior pass's dates and line numbers. |
| Photos, screenshots, binaries and personal data exports/backups | [observed] None opened in this continuation; the earlier evidence files record the same exclusion. Code quotations mentioning such resources do not imply they were opened. |
| Probe Export button and saved answers | [observed] No JSON answer export was created or read. The requested button remains in the self-contained probe; its download behaviour is unverified. |
| Full original reading checklist | [observed] The saved evidence records substantial coverage but no complete file-open log. This continuation cannot certify every requested handbook/memory/context/animation-plan passage was read earlier. |
| Helth css/themes.css | [observed] Earlier saved read failed with “No such file or directory”; built-evidence.md identifies the replacement CSS files inspected. This was not retried. |
| Preference interview and full-size comparison | [observed] No user picks were supplied. p01's scaled frames do not establish usability at 1920px; 1728px shell width is a CSS calculation, not a rendered measurement. |

**Passing the validator will establish a bounded source check.** [observed] [validate_probe.py](validate_probe.py) uses HTMLParser, ID-reference checks and `node --check` on the extracted script if Node exists. Its pattern assertions establish the presence of rules and handlers, not all their runtime outcomes. ID checks cover HTML references, CSS selectors, literal JavaScript lookups and known pair-derived IDs; they are not a general JavaScript execution proof. HTMLParser is not a full HTML conformance validator.

## Three questions that would change the model most

1. **Should twr stay visually flat, or should its controls have depth?** [inferred question] Choose no shadow, hard shadow or soft depth on the same console control (probe p05–06). This would revise §3's shadow and chrome axes: twr retains hairlines, while Helth and Stonks retain depth (REPORT.md §1 and §4).
2. **At 1920px, which combination would you keep: a 65% or 86% shell, with 32px or 48px queue rows?** [inferred question] Keep all clickable controls at least 44px. Answer width and row spacing separately; p01–02 preview the forks. This would separate the stated dislike of thin pages from the currently inferred density preference (REPORT.md §3).
3. **Why was twr's pulse dropped: repetition, distraction from live state, or dislike of visible UI motion generally?** [inferred question] Then choose instant or 215ms finite toggle feedback in p11. The reason would change the motion model more than adopting a particular easing curve; the saved records show the reversal but no raw rationale (REPORT.md §4).

## Final static validation

**The validator exited 0; its exact output follows.** [observed] Command: `python3 research/out/ui-pref/validate_probe.py`. It also refreshes probe-script.js from the embedded script; all writes remain in this output directory.

```text
HTMLParser: PASS; 683 elements; 130 unique IDs; 0 duplicate IDs.
ID references: PASS; 130 distinct targets; 0 missing (HTML, CSS, literal JS and all pair-derived IDs).
Comparisons: PASS; 18 pairs; 10 axes; 36 option cards; 72 pick buttons; A/B/N/X on every pair.
Live-specimen source: PASS; 3 motion pairs (11–13); interaction pairs 14–18 have handlers or live CSS controls.
Layout source: PASS; shell = min(90vw, 1800px) = 1728px at 1920px (90%); centred margins = 96px each.
Accessibility source: PASS; 44px control minimum; 48px hit targets; both theme tokens; focus rules; reduced-motion override. Rendering unverified.
State source: PASS; one key twr.uipref.v1; integer schemaVersion 1; guarded reads/writes; reset undo; JSON export; sample counts.
Offline source: PASS; 0 external resource attributes; 0 CSS imports/URLs; 0 network APIs; 1 public window namespace.
node --check: exit 0; stdout=''; stderr=''.
Browser: NOT RUN; Chromium cannot launch in this sandbox. No visual, persistence, download or focus-flow pass is claimed.
```

## Answers, 2026-11-15

**You answered all 18 pairs, and they point away from twr's flat hairline console toward the neobrutalist skeleton on a dark surface.** Source: `~/Downloads/twr-ui-preferences-v1.json`, exported 2026-11-15 06:38 UTC (12:08 IST), schema 1. All 18 picks were made in the dark theme with reduced motion off, in about 2 minutes (06:36:39 to 06:38:05 UTC). 18 decisive picks, 0 Neither, 0 Can't tell. **One sitting, one theme, one pick per pair:** treat each line as a lead, not a settled rule.

| Pair | Axis | Pick | twr today (`web/shell.html`, 2026-11-15) |
|---|---|---|---|
| p01 | width | 86% frame | the game fills the viewport; applies to pages, not the map |
| p02 | density | 32 px rows | strips pad 10 px, controls 44 px high |
| p03 | density | 8 px gaps | 4 to 8 px |
| p04 | surface | Dark | dark and light, equal |
| p05 | shadow | 5 px hard shadow | no shadow on controls |
| p06 | shadow | Hard, not soft | no shadow |
| p07 | colour | Accent on the button only | matches |
| p08 | type | Mono heading | matches: `dialog h1`, `dialog h2` and bay headers are mono (`web/shell.html:392`, checked 2026-11-16) |
| p09 | type | Mixed case | result title is uppercase |
| p10 | chrome | 3 px border | 1 px borders |
| p11 | motion | 215 ms spring on a toggle | matches (the state spring) |
| p12 | motion | Routine spring, not six steps | matches |
| p13 | motion | 5 px press travel | press spring, no travel |
| p14 | feedback | Remove, then undo | matches the house rule |
| p15 | input | Visible target boundary | matches |
| p16 | type | Normal wrapping | result title uses `text-wrap: balance` |
| p17 | feedback | Acknowledgement beside the action | not checked |
| p18 | input | Visible key hint | verbs show their key |

**The three open questions, answered.**

1. **Depth, not flat.** p05 and p06 both chose the 5 px hard shadow, and p10 chose the 3 px border. That is the cream-neobrutalist control (`memory.md § Visual taste`), picked here on a dark surface. twr today uses 1 px borders and no shadow.
2. **86% width with 32 px rows.** Wide and dense, not wide and airy. 32 px rows are under the 44 px control floor; read this as row spacing, with the clickable targets kept at 44 px (p15 chose visible targets).
3. **The pulse question is half answered.** p11 to p13 chose motion every time (spring toggle, smooth selection, 5 px press travel), so a general dislike of UI motion is ruled out. Why the pulse was dropped (repetition, or distraction from live state) is still not stated.

**Where the picks conflict with twr: 5 rows.** p05/p06 shadow, p10 border weight, p09 casing, p13 press travel, p16 balanced wrapping. Changing any of them is a restyle of `web/shell.html` and needs its own plan; nothing here is applied.
