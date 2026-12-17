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
