"""PLAN-cancel-takeoff.md: cancel take-off by real key, button and radio line.

Run: python3 tools/verify_cancel.py <shots-folder> [page]. Uses the
`threshold` scenario: IGO512 lined up on 29L (index 0), IGO713 on final 2 km
out. In both themes at 1500:
  1. during the roll the hint says "H cancel take-off" and the H button reads
     "Cancel take-off"; H by key cancels; it brakes, stops on the runway,
     says so, and asks for T
  2. the Cancel take-off button cancels
  3. "IGO512 CANCEL TAKEOFF" typed on the radio line cancels; the radio
     offers CANCEL, not HOLD, during the roll
  4. above the cut-off (60 m/s) H is refused inline and the roll goes on
The page is paused (Space) for each roll, so only fast_forward moves it."""
import pathlib, sys
from playwright.sync_api import sync_playwright

PAGE = (pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parents[1] / "dist" / "index.html").resolve().as_uri()
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
res = []
def check(ok, msg): res.append(bool(ok)); print(("PASS " if ok else "FAIL ") + msg, flush=True)
def app(pg, js): return pg.evaluate(f"(() => {{ const a = TWR.app; return {js}; }})()")
def frame(pg): pg.evaluate("new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
def phase(pg): return app(pg, "a.phase(0)")
def text(pg, sel): return pg.text_content(sel) or ""

def rolling(pg, ticks):
    """Fresh threshold scenario, paused, IGO512 selected and rolling for `ticks`."""
    check(app(pg, "a.load_scenario('threshold')"), "scenario threshold loads"); frame(pg)
    if not pg.is_visible("#paused"):
        pg.keyboard.press(" "); frame(pg)
    # Keys typed into the radio field are words, not verbs: leave it first.
    pg.evaluate("document.activeElement && document.activeElement.blur()")
    pg.click("#strip0"); frame(pg)
    pg.keyboard.press("k"); frame(pg)
    app(pg, f"a.fast_forward({ticks})"); frame(pg)
    return phase(pg)

def stops(pg):
    t = 0
    while app(pg, "a.phase(0)").startswith("RejectedRoll") and "stopped" not in text(pg, "#state0") and t < 4000:
        app(pg, "a.fast_forward(50)"); frame(pg); t += 50
    return t

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for theme in ("dark", "light"):
        pg = b.new_page(viewport={"width": 1500, "height": 950})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
        pg.goto(PAGE + "?mode=practice&seed=1"); pg.wait_for_timeout(700); frame(pg)
        if pg.get_attribute("html", "data-theme") != theme: pg.click("#theme"); frame(pg)
        tag = f"[{theme}]"

        # 1. key. 300 ticks: 15,000 mdm per tick, 30 m/s, well under the cut-off.
        ph = rolling(pg, 300)
        hint = text(pg, "#sel-hint")
        btn = pg.locator('#sel-verbs button[data-key="H"]')
        check(ph.startswith("TakeoffRoll") and "H cancel take-off" in hint, f"{tag} rolling: {ph}, hint {hint!r}")
        check(btn.count() == 1 and "cancel take-off" in btn.inner_text().lower(), f"{tag} H button reads {btn.all_inner_texts()}")
        pg.keyboard.press("h"); frame(pg)
        check(phase(pg).startswith("RejectedRoll") and "braking" in text(pg, "#state0"), f"{tag} H by key cancels: {text(pg, '#state0')!r}")
        t = stops(pg)
        st = text(pg, "#state0")
        check("stopped on the runway" in st and "T to vacate" in st, f"{tag} stops after {t} ticks: {st!r}")
        check("T" in app(pg, "a.verbs(0)"), f"{tag} T offered once stopped: {app(pg, 'a.verbs(0)')}")
        pg.screenshot(path=str(OUT / f"cancel_stopped_{theme}.png"))

        # 2. button
        rolling(pg, 300)
        pg.click('#sel-verbs button[data-key="H"]'); frame(pg)
        check(phase(pg).startswith("RejectedRoll"), f"{tag} the Cancel take-off button cancels: {phase(pg)}")

        # 3. radio line, typed
        rolling(pg, 300)
        pg.click("#radio-in"); pg.fill("#radio-in", "IGO512 "); pg.dispatch_event("#radio-in", "input"); frame(pg)
        offered = pg.evaluate("[...document.querySelectorAll('#radio-next button')].map(b => b.dataset.word)")
        check("CANCEL" in offered and "HOLD" not in offered, f"{tag} radio offers during the roll: {offered}")
        pg.fill("#radio-in", "IGO512 CANCEL TAKEOFF"); pg.dispatch_event("#radio-in", "input")
        pg.press("#radio-in", "Enter"); frame(pg)
        check(phase(pg).startswith("RejectedRoll"), f"{tag} typed CANCEL TAKEOFF cancels: {phase(pg)}, said {text(pg, '#radio-said')!r}")

        # 4. past the cut-off: 650 ticks is 32,500 mdm per tick, 65 m/s.
        ph = rolling(pg, 650)
        check(ph.startswith("TakeoffRoll"), f"{tag} rolling at 65 m/s: {ph}")
        pg.keyboard.press("h"); frame(pg)
        note = text(pg, "#sel-notice")
        check(phase(pg).startswith("TakeoffRoll") and "too fast to stop" in note, f"{tag} past the cut-off H is refused inline: {phase(pg)}, {note!r}")
        check("H" not in app(pg, "a.verbs(0)"), f"{tag} no H offered past the cut-off")
        pg.screenshot(path=str(OUT / f"cancel_refused_{theme}.png"))

        check(not errs, f"{tag} no console errors ({errs[:2]})")
        pg.close()
    b.close()

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
