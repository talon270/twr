
(function () {
  "use strict";
  const KEY = "twr.uipref.v1";
  const SCHEMA_VERSION = 1;
  const PAIRS = [{"id": "p01", "axis": "width", "title": "How much of the frame should the console use?", "a": "65% frame", "b": "86% frame", "sa": "index.html · nothing · 1px border; 8px radius; mono labels", "sb": "index.html · nothing · 1px border; 8px radius; mono labels"}, {"id": "p02", "axis": "density", "title": "How close should queue rows sit?", "a": "32px rows", "b": "48px rows", "sa": "index.html · nothing · 1px border; 8px radius; mono labels", "sb": "index.html · nothing · 1px border; 8px radius; mono labels"}, {"id": "p03", "axis": "density", "title": "How much space belongs between modules?", "a": "8px gaps", "b": "16px gaps", "sa": "index.html · nothing · 8px radius reused as test gap", "sb": "index.html · bento · gap:16px"}, {"id": "p04", "axis": "surface", "title": "Which surface belongs behind the same console?", "a": "Paper", "b": "Dark", "sa": "index.html · cream · #f8efd9; #ffffff; #111111; 5px 5px 0", "sb": "animations.html · :root[data-theme=\"dark\"] · #171a22; #222631; #f3efe6"}, {"id": "p05", "axis": "shadow", "title": "Does the control need a hard shadow?", "a": "5px hard shadow", "b": "No shadow", "sa": "index.html · cream · #f8efd9; #ffffff; #111111; 5px 5px 0", "sb": "index.html · nothing · 1px border; 8px radius; mono labels"}, {"id": "p06", "axis": "shadow", "title": "Which shadow reads as a control?", "a": "Hard shadow", "b": "Soft shadow", "sa": "index.html · cream · #f8efd9; #ffffff; #111111; 5px 5px 0", "sb": "index.html · flat · 0 1px 2px rgb(0 0 0 / .35), inset 0 1px 0 rgb(255 255 255 / .22)"}, {"id": "p07", "axis": "colour", "title": "How far should the accent extend?", "a": "Button only", "b": "Button and heading", "sa": "animations.html · :root · --accent:#2948b1; --on-accent:#fff", "sb": "animations.html · :root · same tokens"}, {"id": "p08", "axis": "type", "title": "Which face belongs on a heading?", "a": "Sans heading", "b": "Mono heading", "sa": "index.html · nothing · 1px border; 8px radius; mono labels", "sb": "index.html · nothing · 1px border; 8px radius; mono labels"}, {"id": "p09", "axis": "type", "title": "How should the heading be cased?", "a": "Mixed case", "b": "Uppercase", "sa": "index.html · quiet · mixed-case headings", "sb": "index.html · nothing · uppercase mono labels"}, {"id": "p10", "axis": "chrome", "title": "How heavy should the panel boundary be?", "a": "1px border", "b": "3px border", "sa": "index.html · nothing · 1px border; 8px radius; mono labels", "sb": "index.html · cream · #f8efd9; #ffffff; #111111; 5px 5px 0"}, {"id": "p11", "axis": "motion", "title": "Should a toggle show its travel?", "a": "Instant", "b": "215ms spring", "sa": "animations.html · spec-toggle · specimen adapted with md/designs.md --spring-routine; k1200 / damping 1 / 215ms", "sb": "animations.html · spec-toggle · specimen adapted with md/designs.md --spring-routine; k1200 / damping 1 / 215ms"}, {"id": "p12", "axis": "motion", "title": "Should a selection move smoothly or in steps?", "a": "Routine spring", "b": "Six steps", "sa": "animations.html · spec-tabs · specimen adapted with md/designs.md --spring-routine; k1200 / damping 1 / 215ms", "sb": "animations.html · stepped · steps(6,end)"}, {"id": "p13", "axis": "motion", "title": "Should pressing a control move its surface?", "a": "No travel", "b": "5px travel", "sa": "animations.html · spec-press · 280ms; 5px hard shadow", "sb": "animations.html · spec-press · translate(5px,5px); 280ms"}, {"id": "p14", "axis": "feedback", "title": "When removing a draft note, when should reversal happen?", "a": "Remove, then undo", "b": "Confirm, then remove", "sa": "ui-tips.html · undo-toasts · live interaction adapted below", "sb": "ui-tips.html · undo-toasts · live interaction adapted below"}, {"id": "p15", "axis": "input", "title": "Should a 48px target show its full boundary?", "a": "Visible target", "b": "Unboxed target", "sa": "ui-tips.html · hit-slop · live interaction adapted below", "sb": "ui-tips.html · hit-slop · live interaction adapted below"}, {"id": "p16", "axis": "type", "title": "Should a heading balance its lines?", "a": "Normal wrapping", "b": "Balanced wrapping", "sa": "ui-tips.html · balanced-headers · live interaction adapted below", "sb": "ui-tips.html · balanced-headers · live interaction adapted below"}, {"id": "p17", "axis": "feedback", "title": "Where should a save acknowledgement appear?", "a": "Beside the action", "b": "At the card’s bottom", "sa": "index.html · nothing · [SAVED] inline", "sb": "ui-tips.html · undo-toasts · live interaction adapted below"}, {"id": "p18", "axis": "input", "title": "Should the action expose its key?", "a": "Visible key hint", "b": "No key hint", "sa": "ui-tips.html · command-menu · live interaction adapted below", "sb": "ui-tips.html · command-menu · live interaction adapted below"}];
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
