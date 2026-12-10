"""Build 18 isolated comparisons; their picks are evidence, not a taste score."""
from pathlib import Path
import html
import json
import re

OUT = Path(__file__).parent
CAT = OUT.parents[3] / 'design-catalogue'
# Read only catalogue code. No app data is part of this probe.
motion = (CAT / 'animations.html').read_text()
designs = (CAT.parent / 'md/designs.md').read_text()
spring = re.search(r'--spring-routine: (linear\([^;]+\));', designs).group(1)

def src(file, ident, passage):
    return f'{file} · {ident} · {passage}'

LOOK = src('index.html', 'nothing', '1px border; 8px radius; mono labels')
CREAM = src('index.html', 'cream', '#f8efd9; #ffffff; #111111; 5px 5px 0')
FLAT = src('index.html', 'flat', '0 1px 2px rgb(0 0 0 / .35), inset 0 1px 0 rgb(255 255 255 / .22)')
TIP = lambda ident: src('ui-tips.html', ident, 'live interaction adapted below')
MOT = lambda ident: src('animations.html', 'spec-'+ident, 'specimen adapted with md/designs.md --spring-routine; k1200 / damping 1 / 215ms')

def panel(extra='', heading='Runway 29L', body='AIC204 · ready for departure'):
    return f'<div class="sample-panel {extra}"><h3>{heading}</h3><p>{body}</p><button type="button" data-demo="save">Save note</button><p class="demo-status" role="status">Ready</p></div>'

def rows(extra=''):
    return '<div class="sample-panel '+extra+'"><h3>Departure queue</h3><div class="queue">'+''.join(f'<div><b>{call}</b><span>{time}</span><span>Ready</span></div>' for call,time in [('AIC204','00:32'),('IGO615','01:08'),('VTI302','02:14'),('AXB901','03:27')])+'</div></div>'

def toggle(extra):
    return f'<button type="button" class="switch {extra}" data-demo="toggle" aria-pressed="false" aria-label="Toggle runway lights"><span class="thumb"></span></button><p class="demo-status" role="status">Lights off</p>'

def tabs(extra):
    return f'<div class="tabs {extra}"><button type="button" data-demo="tab" data-index="0" aria-pressed="true">Arrival</button><button type="button" data-demo="tab" data-index="1" aria-pressed="false">Ground</button><button type="button" data-demo="tab" data-index="2" aria-pressed="false">Departure</button><span class="indicator"></span></div><p class="demo-status" role="status">Arrival selected</p>'

PAIRS=[]
def pair(axis,title,a,b,ha,hb,sa,sb,note):
    PAIRS.append(dict(id=f'p{len(PAIRS)+1:02}',axis=axis,title=title,a=a,b=b,ha=ha,hb=hb,sa=sa,sb=sb,note=note))

pair('width','How much of the frame should the console use?','65% frame','86% frame',
     '<div class="viewport"><div class="mini-console w65">'+rows()+'</div></div>',
     '<div class="viewport"><div class="mini-console w86">'+rows()+'</div></div>',LOOK,LOOK,
     'Only shell width changes. These are scaled frames, not a 1920px usability test. Ratios come from memory.md § Layout and speedcubing/NOTES.md; the component comes from nothing.')
pair('density','How close should queue rows sit?','32px rows','48px rows',rows('dense'),rows('airy'),LOOK,LOOK,
     'Only row height changes. Rows contain no controls. The 32px and 48px test levels are authored; every control remains at least 44px.')
pair('density','How much space belongs between modules?','8px gaps','16px gaps',
     '<div class="modules gap8">'+rows()+panel()+'</div>', '<div class="modules gap16">'+rows()+panel()+'</div>',
     src('index.html','nothing','8px radius reused as test gap'),src('index.html','bento','gap:16px'),
     'Only the gap changes. Using the Nothing radius as a gap is an authored comparison, not its prescribed layout.')
pair('surface','Which surface belongs behind the same console?','Paper','Dark',panel('paper'),panel('night'),
     CREAM,src('animations.html',':root[data-theme="dark"]','#171a22; #222631; #f3efe6'),
     'Only the surface palette changes, including readable foregrounds. Both use the same border, font and layout. These swatches stay fixed when the surrounding page theme changes.')
pair('shadow','Does the control need a hard shadow?','5px hard shadow','No shadow',panel('hard'),panel(),CREAM,LOOK,
     'Only shadow changes. Neither option moves on hover.')
pair('shadow','Which shadow reads as a control?','Hard shadow','Soft shadow',panel('hard'),panel('soft'),CREAM,FLAT,
     'Only shadow changes. The soft recipe is Flat 2.0, not a full neumorphic redesign.')
pair('colour','How far should the accent extend?','Button only','Button and heading',panel('accent-button'),panel('accent-heading'),
     src('animations.html',':root','--accent:#2948b1; --on-accent:#fff'),src('animations.html',':root','same tokens'),
     'Only accent coverage changes. The hue, wording, geometry and button remain the same.')
pair('type','Which face belongs on a heading?','Sans heading','Mono heading',panel(),panel('mono-heading'),LOOK,LOOK,
     'Only the heading family changes. System fallbacks are intentional; no downloaded font is used.')
pair('type','How should the heading be cased?','Mixed case','Uppercase',panel(),panel('caps-heading'),
     src('index.html','quiet','mixed-case headings'),src('index.html','nothing','uppercase mono labels'),
     'Only case changes. Both headings use the same sans font and weight; this does not compare the complete looks.')
pair('chrome','How heavy should the panel boundary be?','1px border','3px border',panel('thin'),panel('thick'),LOOK,CREAM,
     'Only border width changes. Both panels have the same external dimensions and no shadow.')
pair('motion','Should a toggle show its travel?','Instant','215ms spring',toggle('instant'),toggle('routine'),MOT('toggle'),MOT('toggle'),
     'Activate both switches. Only duration changes: 0 versus the catalogue routine spring. Reduced motion makes both instant; choose Can’t tell in that case.')
pair('motion','Should a selection move smoothly or in steps?','Routine spring','Six steps',tabs('routine'),tabs('stepped'),MOT('tabs'),src('animations.html','stepped','steps(6,end)'),
     'Select the same tab on each side. Both last 215ms and move 75px per tab; only the easing changes. Using stepped easing on tabs is a test adaptation.')
pair('motion','Should pressing a control move its surface?','No travel','5px travel',
     '<button type="button" class="press static" data-demo="press" aria-pressed="false">Press and release</button><p class="demo-status" role="status">Ready</p>',
     '<button type="button" class="press travel" data-demo="press" aria-pressed="false">Press and release</button><p class="demo-status" role="status">Ready</p>',
     src('animations.html','spec-press','280ms; 5px hard shadow'),src('animations.html','spec-press','translate(5px,5px); 280ms'),
     'Hold with pointer or Space; release to return. Only travel changes; the shadow stays fixed to isolate it. This is a transition adaptation of the catalogue keyframes.')
pair('feedback','When removing a draft note, when should reversal happen?','Remove, then undo','Confirm, then remove',
     '<div class="draft">Draft: hold at A1</div><button type="button" data-demo="delete-undo">Remove draft</button><div class="local-toast" role="status" hidden>Draft removed. <button type="button" data-demo="restore">Undo</button></div>',
     '<div class="draft">Draft: hold at A1</div><button type="button" data-demo="ask-delete">Remove draft</button><div class="confirm-box" hidden><p>Remove this draft?</p><button type="button" data-demo="confirm-delete">Remove</button><button type="button" data-demo="cancel-delete">Keep</button></div><button type="button" data-demo="restore" hidden>Restore demo draft</button><p class="demo-status" role="status"></p>',
     TIP('undo-toasts'),TIP('undo-toasts'),
     'Only the decision sequence changes. This removes a local demonstration draft, never a clearance. The confirmation is inline; there is no browser confirm().')
pair('input','Should a 48px target show its full boundary?','Visible target','Unboxed target',
     '<button type="button" class="hit-button outlined" data-demo="hit" aria-label="Add a note">+</button><p class="demo-status" role="status">0 activations</p>',
     '<button type="button" class="hit-button" data-demo="hit" aria-label="Add a note">+</button><p class="demo-status" role="status">0 activations</p>',TIP('hit-slop'),TIP('hit-slop'),
     'Only the visible boundary changes. Both targets are 48×48px. This tests whether the target needs visible chrome; it does not test smaller unsafe targets.')
pair('type','Should a heading balance its lines?','Normal wrapping','Balanced wrapping',
     '<h3 class="balance-heading">Good interfaces make room for the details.</h3>',
     '<h3 class="balance-heading balanced">Good interfaces make room for the details.</h3>',TIP('balanced-headers'),TIP('balanced-headers'),
     'Only text-wrap changes. Use the shared width control below. If both look identical at a width, choose Can’t tell.')
pair('feedback','Where should a save acknowledgement appear?','Beside the action','At the card’s bottom',
     '<button type="button" data-demo="save">Save note</button><p class="demo-status" role="status">Ready</p>',
     '<button type="button" data-demo="save">Save note</button><p class="demo-status placed-toast" role="status">Ready</p>',
     src('index.html','nothing','[SAVED] inline'),TIP('undo-toasts'),
     'Only acknowledgement position changes. Text and persistence are identical; the bottom message stays inside its card to avoid obscuring the other option.')
pair('input','Should the action expose its key?','Visible key hint','No key hint',
     '<button type="button" data-demo="send">Send clearance</button><p class="key-hint">Enter sends while this card has focus</p><p class="demo-status" role="status">Draft ready</p>',
     '<button type="button" data-demo="send">Send clearance</button><p class="key-hint invisible" aria-hidden="true">Enter sends while this card has focus</p><p class="demo-status" role="status">Draft ready</p>',TIP('command-menu'),TIP('command-menu'),
     'Only the visible shortcut hint changes; both cards accept Enter when focused. This is a command-menu discoverability adaptation, not a complete command palette.')

cards=[]
for i,p in enumerate(PAIRS):
    opts=[]
    for side in ('a','b'):
        opts.append(f'''<article class="option" id="{p['id']}-{side}" tabindex="0" aria-labelledby="{p['id']}-{side}-title">
<h3 id="{p['id']}-{side}-title">{side.upper()} · {html.escape(p[side])}</h3>
<div class="stage">{p['h'+side]}</div>
<p class="citation">[observed source] {html.escape(p['s'+side])}</p></article>''')
    shared='<label class="width-control">Heading width <input type="range" data-width min="160" max="340" value="240" step="10"><output>240px</output></label>' if p['id']=='p16' else ''
    picks=''.join(f'<button type="button" data-pick="{value}" aria-pressed="false">{label}</button>' for value,label in [('A','A · '+p['a']),('B','B · '+p['b']),('N','N · Neither'),('X','X · Can’t tell')])
    cards.append(f'''<section class="pair" id="{p['id']}" aria-labelledby="{p['id']}-title" {'hidden' if i else ''}>
<p class="eyebrow">{i+1:02} / 18 · {p['axis']}</p><h2 id="{p['id']}-title" tabindex="-1">{p['title']}</h2>
<p class="test-note">{html.escape(p['note'])}</p><div class="options">{''.join(opts)}</div>{shared}
<div class="picks" role="group" aria-label="Choose one option">{picks}</div><p class="pick-state" role="status">No pick yet</p></section>''')

CSS='''
:root{color-scheme:light;--bg:#f7f0d8;--surface:#fffdf7;--panel:#fff;--ink:#24201b;--muted:#625b4f;--line:#b4ab96;--accent:#2948b1;--on-accent:#fff;--grid:#e7e0cc;--soft:#e2e8fa;--spring:SPRING;--sans:"Liberation Sans","Segoe UI",Arial,sans-serif;--mono:"Liberation Mono",Consolas,monospace}
:root[data-theme="dark"]{color-scheme:dark;--bg:#171a22;--surface:#222631;--panel:#2c313e;--ink:#f3efe6;--muted:#bbbfc9;--line:#686d7b;--accent:#b5c5ff;--on-accent:#1d294d;--grid:#303440;--soft:#333f60}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 var(--sans)}
.shell{width:90vw;max-width:1800px;margin:0 auto;padding:28px 0 100px}header{border-bottom:1px solid var(--ink);padding-bottom:20px}.topline,.toolbar,.navigation,.picks{display:flex;gap:12px;align-items:center;flex-wrap:wrap}.topline{justify-content:space-between}h1{font-size:clamp(28px,3vw,48px);line-height:1.1;margin:8px 0 16px}h2{font-size:clamp(24px,2.1vw,36px);line-height:1.2;margin:8px 0 16px}h3{margin:0 0 14px;font-size:19px}p{margin:8px 0 16px}.eyebrow,.citation,.key-hint{font:12px/1.5 var(--mono)}.eyebrow{letter-spacing:.08em;text-transform:uppercase}.citation{color:var(--muted);overflow-wrap:anywhere;margin-top:20px}.test-note{max-width:100ch}.pair{padding:24px 0}.options{display:grid;grid-template-columns:1fr 1fr;gap:24px}.option{border:1px solid var(--line);background:var(--surface);border-radius:8px;padding:24px;min-width:0}.stage{min-height:280px;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;background:var(--panel);border-radius:8px}.stage>.demo-status{margin-bottom:0}.option[data-selected="true"]{outline:3px solid var(--accent);outline-offset:3px}
button,select,input{font:inherit}button,select{min-width:44px;min-height:44px;border:1px solid var(--ink);border-radius:4px;padding:8px 14px;color:var(--ink);background:var(--panel);cursor:pointer}button:hover{background:var(--soft)}button[aria-pressed="true"]{background:var(--ink);color:var(--bg)}button:disabled{opacity:.5;cursor:default}button:focus-visible,select:focus-visible,input:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--accent);outline-offset:4px}input[type="range"]{min-height:44px;width:min(340px,100%)}[hidden]{display:none!important}.picks{margin-top:24px}.picks button{flex:1 1 180px}.navigation{border-top:1px solid var(--line);padding-top:20px;justify-content:space-between}.navigation label{display:flex;align-items:center;gap:12px}.sample-panel{width:100%;max-width:440px;border:1px solid var(--ink);border-radius:8px;padding:20px;background:var(--surface);color:var(--ink)}.sample-panel p{font-size:15px}.sample-panel button{background:var(--panel);color:var(--ink)}.queue>div{display:grid;grid-template-columns:1fr 1fr 1fr;align-items:center;gap:4px;min-height:40px;font:13px var(--mono);border-bottom:1px solid var(--line)}.queue span{text-align:right}.dense .queue>div{min-height:32px}.airy .queue>div{min-height:48px}.modules{display:grid;width:100%;justify-items:center}.gap8{gap:8px}.gap16{gap:16px}.viewport{width:100%;min-height:250px;background:var(--grid);display:flex;justify-content:center;align-items:center}.mini-console .sample-panel{padding:10px}.mini-console .queue>div{font-size:clamp(8px,.9vw,13px)}.mini-console h3{font-size:16px}.w65{width:65%}.w86{width:86%}
.paper{--surface:#f8efd9;--panel:#fff;--ink:#111;--line:#4a443b;--bg:#f8efd9;color-scheme:light}.night{--surface:#171a22;--panel:#222631;--ink:#f3efe6;--line:#686d7b;--bg:#171a22;color-scheme:dark}.hard{box-shadow:5px 5px 0 var(--ink)}.soft{box-shadow:0 1px 2px rgb(0 0 0 / .35),inset 0 1px 0 rgb(255 255 255 / .22)}.accent-button button,.accent-heading button,.accent-heading h3{background:var(--accent);color:var(--on-accent)}.accent-button h3,.accent-heading h3{padding:8px}.mono-heading h3{font-family:var(--mono)}.caps-heading h3{text-transform:uppercase}.thin{border-width:1px}.thick{border-width:3px;padding:18px}.switch{width:90px;height:44px;border:2px solid var(--ink);border-radius:25px;background:var(--grid);padding:4px;display:block}.thumb{display:block;width:32px;height:32px;border-radius:50%;border:2px solid var(--ink);background:var(--surface);transform:translateX(0)}.switch[aria-pressed="true"]{background:var(--soft)}.switch[aria-pressed="true"] .thumb{transform:translateX(46px)}.routine .thumb,.routine .indicator{transition:transform 215ms ease-out}.tabs{width:225px;border-bottom:2px solid var(--line);position:relative;display:flex;padding-bottom:12px;font:650 12px var(--sans)}.tabs button{width:75px;padding:4px;font-size:11px;border:0;background:none;color:var(--ink)}.tabs button[aria-pressed="true"]{background:var(--soft);color:var(--ink)}.indicator{position:absolute;bottom:-2px;left:0;width:75px;height:4px;background:var(--accent)}.stepped .indicator{transition:transform 215ms steps(6,end)}.press{padding:13px 24px;border:2px solid var(--ink);background:var(--accent);color:var(--on-accent);font:750 13px var(--sans);box-shadow:5px 5px 0 var(--ink);transition:transform 280ms ease-out}.press.travel:active,.press.travel.held{transform:translate(5px,5px)}.press.static:active,.press.static.held{transform:none}.hit-button{display:grid;place-items:center;width:48px;height:48px;padding:15px;background:transparent;color:var(--accent);border:1px solid transparent;border-radius:4px;font-size:18px}.hit-button.outlined{border-color:var(--ink)}.balance-heading{font-size:clamp(18px,1.7vw,24px);font-weight:600;line-height:1.15;letter-spacing:-.045em;margin:15px 0 0;width:240px;max-width:100%;text-wrap:wrap;overflow-wrap:normal}.balance-heading.balanced{text-wrap:balance}.width-control{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:20px 0}.local-toast,.confirm-box{border:1px solid var(--ink);padding:12px;background:var(--soft)}.draft{border-bottom:1px solid var(--line);padding:12px}#p17 .stage{justify-content:flex-start;padding-top:90px}.placed-toast{position:absolute;bottom:12px;left:16px;right:16px;text-align:center}.invisible{visibility:hidden}.stage:has(.key-hint){justify-content:flex-start;padding-top:60px}#toast{position:fixed;bottom:16px;left:5vw;right:5vw;z-index:4;background:var(--ink);color:var(--bg);padding:16px;display:flex;align-items:center;gap:20px;box-shadow:0 4px 20px #0004}#toast button{background:var(--bg);color:var(--ink)}.table-wrap{overflow:auto}table{border-collapse:collapse;width:100%;margin:24px 0}th,td{text-align:left;padding:12px;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}th{font-size:13px}.storage-note{color:var(--muted)}.results-actions{margin:20px 0}noscript{display:block;padding:24px;border:3px solid currentColor}
@supports(transition-timing-function:linear(0,1)){.routine .thumb,.routine .indicator{transition-timing-function:var(--spring)}}
@media(max-width:760px){.shell{width:94vw}.options{grid-template-columns:1fr}.option{padding:16px}.stage{min-height:230px}.topline{align-items:flex-start}.navigation{align-items:flex-start}.navigation label{flex-wrap:wrap}.picks button{flex-basis:42%}.mini-console .queue>div{font-size:11px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.press.travel:active,.press.travel.held{transform:none}}
'''.replace('SPRING', spring)

DATA=[{k:v for k,v in p.items() if k in ('id','axis','title','a','b','sa','sb')} for p in PAIRS]
JS='''
(function () {
  "use strict";
  const KEY = "twr.uipref.v1";
  const SCHEMA_VERSION = 1;
  const PAIRS = PAIR_DATA;
  const AXES = ["width","density","surface","shadow","colour","type","chrome","motion","feedback","input"];
  const $ = id => document.getElementById(id);
  const sections = PAIRS.map(pair => $(pair.id));
  const motionQuery = matchMedia("(prefers-reduced-motion: reduce)");
  const themeQuery = matchMedia("(prefers-color-scheme: dark)");
  let state = {schemaVersion:SCHEMA_VERSION,theme:themeQuery.matches?"dark":"light",picks:{}};
  let index = 0;
  let undo = null;
  let writable = true;
  let storageMessage = "Picks save on this browser under twr.uipref.v1. File storage behaviour depends on your browser.";
  function valid(value) {
    return value && value.schemaVersion === SCHEMA_VERSION && ["light","dark"].includes(value.theme) && value.picks && typeof value.picks === "object" && !Array.isArray(value.picks) &&
      Object.entries(value.picks).every(([id,pick]) => PAIRS.some(p=>p.id===id) && pick && ["A","B","N","X"].includes(pick.choice) && typeof pick.at === "string" && ["light","dark"].includes(pick.theme) && typeof pick.reducedMotion === "boolean");
  }
  try {
    const raw = localStorage.getItem(KEY);
    if (raw !== null) {
      const saved = JSON.parse(raw);
      if (!valid(saved)) throw new Error("Unknown or damaged schema");
      state = saved;
    }
  } catch (_) {
    writable = false;
    storageMessage = "Saved state could not be read or has an unknown schema. It will not be overwritten. New picks stay in memory; Export downloads them.";
  }
  function persist() {
    if (writable) {
      try { localStorage.setItem(KEY, JSON.stringify(state)); }
      catch (_) { writable=false; storageMessage="Storage is unavailable. Picks stay in memory; Export downloads them."; }
    }
    $("storage").textContent = storageMessage;
  }
  function totals() {
    return AXES.map(axis => {
      const pairs=PAIRS.filter(p=>p.axis===axis), row={axis,offered:pairs.length,A:0,B:0,N:0,X:0,answered:0,decisive:0};
      pairs.forEach(p=>{const pick=state.picks[p.id];if(pick){row[pick.choice]++;row.answered++;if(["A","B"].includes(pick.choice))row.decisive++;}});
      return row;
    });
  }
  function renderResults() {
    $("axis-rows").replaceChildren();
    totals().forEach(row=>{
      const tr=document.createElement("tr");
      [row.axis,row.offered,row.answered,row.decisive,row.A,row.B,row.N,row.X].forEach(value=>{const td=document.createElement("td");td.textContent=value;tr.append(td);});
      $("axis-rows").append(tr);
    });
    $("pick-rows").replaceChildren();
    PAIRS.forEach(p=>{
      const pick=state.picks[p.id],tr=document.createElement("tr");
      const label=pick ? ({A:p.a,B:p.b,N:"Neither",X:"Can’t tell"})[pick.choice] : "Unanswered";
      [p.id,p.axis,p.title,label,pick?`${pick.theme}; ${pick.reducedMotion?"reduced":"full"} motion`:"—"].forEach(value=>{const td=document.createElement("td");td.textContent=value;tr.append(td);});
      $("pick-rows").append(tr);
    });
  }
  function update() {
    document.documentElement.dataset.theme=state.theme;
    $("theme").textContent=state.theme==="dark"?"Use light theme":"Use dark theme";
    $("progress").textContent=`${Object.keys(state.picks).length} / ${PAIRS.length} answered`;
    $("motion-note").textContent=motionQuery.matches?"Reduced motion is on. Motion comparisons are instant; Can’t tell records that limit.":"Motion is on. Nothing moves until you activate a specimen.";
    sections.forEach((section,i)=>{
      const pick=state.picks[PAIRS[i].id];
      section.querySelectorAll("[data-pick]").forEach(button=>button.setAttribute("aria-pressed",String(pick?.choice===button.dataset.pick)));
      section.querySelectorAll(".option").forEach((option,j)=>option.dataset.selected=String(pick?.choice===(j===0?"A":"B")));
      section.querySelector(".pick-state").textContent=pick?`Recorded: ${{A:PAIRS[i].a,B:PAIRS[i].b,N:"Neither",X:"Can’t tell"}[pick.choice]}. Change it at any time.`:"No pick yet";
    });
    renderResults();
  }
  function show(next,focus=true) {
    index=Math.max(0,Math.min(PAIRS.length-1,next));
    sections.forEach((section,i)=>section.hidden=i!==index);
    $("probe").hidden=false;$("results").hidden=true;$("jump").value=String(index);
    $("previous").disabled=index===0;$("next").disabled=index===PAIRS.length-1;
    if(focus) $(PAIRS[index].id+"-title").focus();
  }
  function choose(choice) {
    state.picks[PAIRS[index].id]={choice,at:new Date().toISOString(),theme:state.theme,reducedMotion:motionQuery.matches};
    persist();update();
    // A pick moves on to the next pair, so the A / B / N keys alone get through all of them;
    // Previous, or the left arrow, comes back to change one.
    if(index<PAIRS.length-1)show(index+1);
  }
  function demo(button) {
    const stage=button.closest(".stage"),kind=button.dataset.demo,status=stage.querySelector(".demo-status");
    if(kind==="toggle") {const on=button.getAttribute("aria-pressed")!=="true";button.setAttribute("aria-pressed",String(on));status.textContent=on?"Lights on":"Lights off";}
    if(kind==="tab") {const tabs=button.closest(".tabs");tabs.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",String(b===button)));tabs.querySelector(".indicator").style.transform=`translateX(${Number(button.dataset.index)*75}px)`;status.textContent=button.textContent+" selected";}
    if(kind==="save") status.textContent="[SAVED]";
    if(kind==="send") status.textContent="Demo clearance sent";
    if(kind==="press") status.textContent="Press recorded";
    if(kind==="hit") {const n=Number(button.dataset.count||0)+1;button.dataset.count=n;status.textContent=`${n} activations`;}
    if(kind==="delete-undo") {stage.querySelector(".draft").hidden=true;button.hidden=true;stage.querySelector(".local-toast").hidden=false;stage.querySelector('[data-demo="restore"]').focus();}
    if(kind==="ask-delete") {stage.querySelector(".confirm-box").hidden=false;button.hidden=true;stage.querySelector('[data-demo="confirm-delete"]').focus();}
    if(kind==="cancel-delete") {stage.querySelector(".confirm-box").hidden=true;const trigger=stage.querySelector('[data-demo="ask-delete"]');trigger.hidden=false;trigger.focus();}
    if(kind==="confirm-delete") {stage.querySelector(".draft").hidden=true;stage.querySelector(".confirm-box").hidden=true;const restore=stage.querySelector('[data-demo="restore"]');restore.hidden=false;restore.focus();status.textContent="Draft removed";}
    if(kind==="restore") {stage.querySelector(".draft").hidden=false;const toast=stage.querySelector(".local-toast"),confirm=stage.querySelector(".confirm-box");if(toast)toast.hidden=true;if(confirm){confirm.hidden=true;button.hidden=true;status.textContent="Draft restored";}const trigger=stage.querySelector('[data-demo="delete-undo"], [data-demo="ask-delete"]');trigger.hidden=false;trigger.focus();}
  }
  document.addEventListener("click",event=>{
    const pick=event.target.closest("[data-pick]");if(pick)choose(pick.dataset.pick);
    const button=event.target.closest("[data-demo]");if(button)demo(button);
  });
  document.addEventListener("keydown",event=>{
    if(event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.repeat)return;
    const target=event.target;
    if(target.matches("input,textarea,select")||target.isContentEditable)return;
    if(event.key===" "&&target.matches('[data-demo="press"]'))target.classList.add("held");
    if(event.key==="Enter"&&target.matches(".option")&&target.closest("#p18")){event.preventDefault();demo(target.querySelector('[data-demo="send"]'));return;}
    if($("probe").hidden)return;
    const key=event.key.toUpperCase();if(["A","B","N","X"].includes(key)){event.preventDefault();choose(key);}if(event.key==="ArrowRight"&&index<PAIRS.length-1){event.preventDefault();show(index+1);}if(event.key==="ArrowLeft"&&index>0){event.preventDefault();show(index-1);}
  });
  document.addEventListener("keyup",event=>{if(event.key===" ")document.querySelectorAll(".held").forEach(el=>el.classList.remove("held"));});
  document.addEventListener("focusout",event=>event.target.classList?.remove("held"));
  $("previous").addEventListener("click",()=>show(index-1));
  $("next").addEventListener("click",()=>show(index+1));
  $("jump").addEventListener("change",event=>show(Number(event.target.value)));
  $("theme").addEventListener("click",()=>{state.theme=state.theme==="light"?"dark":"light";persist();update();});
  $("show-results").addEventListener("click",()=>{$("probe").hidden=true;$("results").hidden=false;renderResults();$("results-title").focus();});
  $("back").addEventListener("click",()=>show(index));
  $("reset").addEventListener("click",()=>{
    if(Object.keys(state.picks).length===0){$("toast-text").textContent="No picks to reset.";$("toast").hidden=false;$("undo-reset").hidden=!undo;return;}
    undo=JSON.parse(JSON.stringify(state.picks));state.picks={};persist();update();
    $("toast-text").textContent="Picks reset. Undo stays available until dismissed or this page closes.";$("undo-reset").hidden=false;$("toast").hidden=false;$("undo-reset").focus();
  });
  $("undo-reset").addEventListener("click",()=>{if(!undo)return;state.picks={...undo,...state.picks};undo=null;persist();update();$("toast").hidden=true;$("reset").focus();});
  $("dismiss-toast").addEventListener("click",()=>{undo=null;$("toast").hidden=true;$("reset").focus();});
  function exportData() {
    const payload={...state,exportedAt:new Date().toISOString(),axisTallies:totals(),comparisons:PAIRS,limits:"18 authored comparisons; A/B tallies are not a universal preference score. Neither and Can’t tell remain separate."};
    const blob=new Blob([JSON.stringify(payload,null,2)],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");
    a.href=url;a.download="twr-ui-preferences-v1.json";document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
    $("export-status").textContent="JSON download requested. Browser download completion is not observable here.";
  }
  $("export").addEventListener("click",exportData);
  document.querySelector("[data-width]").addEventListener("input",event=>{const width=event.target.value;$("p16").querySelectorAll(".balance-heading").forEach(h=>h.style.width=width+"px");event.target.nextElementSibling.textContent=width+"px";});
  motionQuery.addEventListener("change",update);
  if(!CSS.supports("text-wrap","balance")) $("support-note").textContent="Balanced wrapping is unsupported in this browser; pair 16 cannot distinguish its options.";
  if(!CSS.supports("transition-timing-function","linear(0, 1)")) $("support-note").textContent+=" Sampled CSS springs are unsupported; ease-out is used. Pairs 11 and 12 do not reproduce the catalogue curve.";
  $("storage").textContent=storageMessage;
  window.UIPREF=Object.freeze({schemaVersion:SCHEMA_VERSION,export:exportData,results:()=>JSON.parse(JSON.stringify(totals()))});
  update();show(0,false);
})();
'''.replace('PAIR_DATA', json.dumps(DATA, ensure_ascii=False).replace('<','\\u003c'))

page='''<!doctype html>
<!-- =====================================================================
     TWR · UI PREFERENCE PROBE
     · Compare 18 isolated choices from the local design catalogue.
     · Keep version 1 picks in one key; export without a network request.
     · Record abstentions and sample counts; infer no automatic winner.
     Public namespace: window.UIPREF
     ===================================================================== -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>twr · Interface choices</title><style>CSS_CONTENT</style></head><body>
<noscript>JavaScript is required to record choices. The first pair remains readable.</noscript>
<div class="shell"><header><div class="topline"><div><p class="eyebrow">twr / preference evidence / version 1</p><h1>Choose the interface you would keep.</h1></div><p id="progress" role="status">0 / 18 answered</p></div>
<p><b>Compare one change at a time.</b> Try both elements, then press A, B, N for neither, or X for can’t tell. Tab reaches every control; Enter or Space activates it. A pick moves to the next pair; Previous or the left arrow comes back.</p>
<p id="motion-note"></p><p id="support-note" role="status"></p>
<div class="toolbar"><button type="button" id="theme">Use dark theme</button><button type="button" id="show-results">Results</button><button type="button" id="export">Export JSON</button><button type="button" id="reset">Reset picks</button></div>
<p id="storage" class="storage-note" role="status"></p><p id="export-status" role="status"></p></header>
<main><div id="probe">PAIR_CONTENT
<nav class="navigation" aria-label="Comparisons"><button type="button" id="previous" disabled>Previous pair</button><label for="jump">Go to pair <select id="jump">JUMP_OPTIONS</select></label><button type="button" id="next">Next pair</button></nav></div>
<section id="results" hidden aria-labelledby="results-title"><h2 id="results-title" tabindex="-1">Picks by axis</h2>
<p><b>Each tally shows its sample size.</b> Answered includes Neither and Can’t tell; A/B choices excludes them. A does not mean the same preference across pairs, so these totals do not rank your taste. Use the per-pair wording below.</p>
<div class="table-wrap"><table><thead><tr><th>Axis</th><th>Offered</th><th>Answered</th><th>A/B choices</th><th>A</th><th>B</th><th>Neither</th><th>Can’t tell</th></tr></thead><tbody id="axis-rows"></tbody></table></div>
<h3>Recorded choices</h3><div class="table-wrap"><table><thead><tr><th>Pair</th><th>Axis</th><th>Question</th><th>Choice</th><th>Viewing conditions</th></tr></thead><tbody id="pick-rows"></tbody></table></div>
<button type="button" id="back">Return to current pair</button></section></main>
<footer><p class="citation">[observed source] Catalogue values: index.html data IDs cream / nothing / flat / quiet / bento; animations.html :root, spec-toggle, spec-tabs, spec-press and language stepped; routine spring from md/designs.md --spring-routine; ui-tips.html hit-slop, undo-toasts, balanced-headers, command-menu. Source identifiers on each card are catalogue data IDs unless prefixed spec-. These are component excerpts, not complete copies of their source styles.</p><p class="citation">[inferred method] One person, 18 comparisons, fixed A/B positions. Results can be affected by order, familiarity and context. No browser verification has been run; see NOTES.md for static checks. Source: this probe’s PAIRS and event handlers.</p></footer></div>
<div id="toast" role="status" aria-live="polite" hidden><span id="toast-text"></span><button type="button" id="undo-reset">Undo reset</button><button type="button" id="dismiss-toast">Dismiss</button></div>
<script>JS_CONTENT</script></body></html>'''
page=page.replace('CSS_CONTENT',CSS).replace('PAIR_CONTENT','\n'.join(cards)).replace('JUMP_OPTIONS',''.join(f'<option value="{i}">{i+1:02} · {p["axis"]}</option>' for i,p in enumerate(PAIRS))).replace('JS_CONTENT',JS)
(OUT/'probe.html').write_text(page)
print(f'BUILD: 18 pairs; 10 axes; {len(page.encode())} bytes; probe.html')
