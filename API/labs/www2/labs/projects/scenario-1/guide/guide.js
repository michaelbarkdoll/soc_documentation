"use strict";
// All core steps, answers and downloads are native HTML.
const nav = document.querySelector("nav");
const section = document.getElementById("outline");
const toggle = document.createElement("button");
toggle.setAttribute("aria-controls", "outline");
function displayMenu(show) {
  toggle.setAttribute("aria-expanded", String(show));
  toggle.textContent = show ? "Hide lesson guide −" : "Show lesson guide +";
  section.hidden = !show;
}
const small = matchMedia("(max-width:48rem)");
toggle.addEventListener("click", () => displayMenu(section.hidden));
small.addEventListener("change", () => displayMenu(!small.matches));
nav.prepend(toggle);
displayMenu(!small.matches);
for (const box of document.querySelectorAll(".codebox")) {
  const code = box.querySelector("code");
  const bar = box.querySelector(".bar");
  const button = document.createElement("button");
  const title = bar.querySelector("strong").textContent;
  button.textContent = "Copy";
  button.setAttribute("aria-label", "Copy " + title);
  const status = document.createElement("span");
  status.setAttribute("role", "status");
  status.hidden = true;
  let timer;
  button.addEventListener("click", async () => {
    clearTimeout(timer);
    status.hidden = false;
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = "Copied";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = "Selected · Ctrl+C or ⌘C";
    }
    timer = setTimeout(() => {status.textContent = "";status.hidden = true;}, 2700);
  });
  bar.append(status,button);
}

// A choice here only shows the corresponding worked example. No network or storage.
for (const exercise of document.querySelectorAll(".interaction")) {
  const status=exercise.querySelector("[role=status]");
  function show(option) {
    status.replaceChildren();
    const title=document.createElement("strong");
    title.textContent=option.dataset.title;
    const explanation=document.createElement("p");
    explanation.textContent=option.dataset.note;
    status.append(title,explanation);
  }
  for (const option of exercise.querySelectorAll("input")) {
    option.addEventListener("change",()=>show(option));
    if (option.checked) show(option);
  }
  exercise.hidden=false;
}

// These activities model a single decision using fictional inputs. No data leaves the page.
for (const panel of document.querySelectorAll("[data-activity]")) {
  const mode = panel.dataset.activity;
  const field = key => panel.querySelector('[name="' + key + '"]');
  const value = key => field(key).value;
  const area = panel.querySelector(".readout");
  function show(heading, ...lines) {
    const title = document.createElement("strong");
    title.textContent = heading;
    area.replaceChildren(title);
    for (const line of lines) {
      const p = document.createElement("p");
      p.textContent = line;
      area.append(p);
    }
  }
  function update(action) {
    switch(mode) {
      case "tools": {
        const tool = value("tool");
        const request = "Requested: " + tool + " {'build': 'practice'}";
        field("invoke").disabled = !action;
        if (action === "request") {
          show(request, "The saved reply names a function. Its result is still hidden. Choose Run tool.");
        } else if (action === "invoke") {
          field("invoke").disabled = true;
          show(request, tool === "read_log" ? "Observed: Menu glow failed to load." : 'Observed: {"glow": true, "input": "controller"}',
            tool === "read_log" ? "Now select Read settings and request the second tool." : "Glow is enabled. The controller setting is still active.");
        } else {
          show("Menu FAIL · controller PASS", "Tool offered: " + tool + ". Choose Show request to see the saved reply.");
        }
        break;
      }
      case "test": {
        const menu = value("version") === "preset";
        const pad = !menu;
        const recommend = menu && (value("test") === "menu" || pad);
        show(menu ? "Menu PASS · controller FAIL" : "Menu FAIL · controller PASS",
          recommend ? "This rule recommends the preset. A visitor cannot press Start. Try the stronger rule." : "The rule rejects this version.",
          "Independent check: failed. The game never entered play with the controller.");
        break;
      }
      case "batch": {
        const first = value("rule") === "first";
        show(first ? "3/4 correct · Printing leads" : "4/4 correct · Network leads",
          first ? "T104 → Printing. This counts an issue that was already fixed." : "T104 → Network. The student still needs VPN access.",
          first ? "Printing 2 · Network 1 · Review 1" : "Printing 1 · Network 2 · Review 1");
        break;
      }
      case "shift": {
        const number = Number(value("extra"));
        const swap = field("swap").checked;
        const score = 4 + number - (swap ? 2 : 0);
        const ids = ["T101","T102","T103","T104","T105","T106"].slice(0,4+number);
        const rows = [swap ? "Network" : "Printing",swap ? "Printing" : "Network","Unclear","Network","Printing","Printing"];
        show("Printing " + (1+number) + " · Network 2 · Review 1",
          ids.map((id,i)=>id+" "+rows[i]).join("  ·  "),
          number < 2 ? "Audit stopped. Missing " + (number ? "T106." : "T105 and T106.") :
          "All six IDs present. " + score + "/6 topics match. " + (swap ? "Hold the report. Check T101 and T102." : "Assign extra staff to Printing."));
        break;
      }
      case "intake": {
        const urgent = value("exam") !== "no";
        if (urgent) show("T102 → Priority → Receipt", "Staff immediately. " + (value("exam")==="yes" ? "The exam is blocked." : "Nobody has confirmed that the exam can continue."), "Queue: staff · sent: false");
        else if (field("connected").checked) show("T102 → classify next", "The new box identifies the next job. No model step ran.", "next: classify · sent: false");
        else show("T102 → unfinished wire","No receipt. Connect the lower route and try again.");
        break;
      }
      case "handbook": {
        const paused = value("ticket") === "T101";
        const match = paused && field("article").checked;
        show(value("ticket") + (paused ? " → paused_job" : " → other"), match ? "Handbook → P17 → Draft → draft review" : "Handbook → No match → staff",
          match ? "The draft can use P17. A worker still needs to check it." : paused ? "The handbook only covers VPN access." : "A paper shortage needs a different solution.");
        break;
      }
      case "review": {
        if (!action) show("Waiting for a reviewer", "Check both sentences against P17, then choose a decision.");
        else {
          const refund = value("draft") === "a";
          const held = action === "hold";
          show("T101 · " + (held ? "held" : "kept for staff") + " · sent: false",
            refund ? (held ? "Good catch. " : "Check again. ") + "P17 does not promise a refund. The draft also misses the instruction about a second pause." :
            (held ? "Look again. " : "Both parts match. ") + "P17 supports Resume and recording the job number if the problem returns.");
        }
        break;
      }
      case "policy": {
        const repeat = value("attempts") === "1";
        const priority = repeat && value("policy") === "new";
        show(priority ? "T101 → Priority → staff" : "T101 → Classify → P17 → Draft → draft review",
          priority ? "The new rule catches the repeat failure before any model step." : repeat ? "The old rule repeats advice Avery already tried." : "A first visit can use the handbook.");
        break;
      }
      case "evening": {
        const id = value("ticket");
        if (value("exam") !== "no") show(id+" → Priority → staff","0 model steps · sent: false", value("exam") === "yes" ? "The blocked exam comes first." : "A missing field needs a person to check.");
        else if (id === "T107") show("T107 → Classify → Clarify","1 model step · sent: false","Which service stopped working?");
        else show("T109 → Classify → Handbook N04 → Draft → Source check","2 model steps · sent: false","Review the VPN draft below.");
        break;
      }
    }
  }
  panel.addEventListener("change",()=>update());
  for (const b of panel.querySelectorAll("button")) b.addEventListener("click",()=>update(b.name));
  update();
  panel.hidden = false;
}
