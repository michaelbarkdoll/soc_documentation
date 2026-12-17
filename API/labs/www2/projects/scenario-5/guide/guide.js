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


"use strict";
// One self-contained practice exercise per page. Nothing is uploaded or persisted.
function runPractice(render) {
  for (const panel of document.querySelectorAll("[data-practice]")) {
    const el = key => panel.querySelector('[name="' + key + '"]');
    const value = key => el(key).value;
    const checked = key => el(key).checked;
    const result = panel.querySelector(".readout");
    function show(heading,...lines) {
      const title=document.createElement("strong");
      title.textContent=heading;
      result.replaceChildren(title);
      for (const line of lines) {
        if (line == null) continue;
        const node=document.createElement('p');
        node.textContent=String(line);
        result.append(node);
      }
    }
    const update=action=>render({kind:panel.dataset.practice,el,value,checked,show,panel,result,action});
    panel.addEventListener('change',event=>update(event.target.name));
    for(const b of panel.querySelectorAll('button')) b.addEventListener('click',()=>update(b.name));
    update();
    panel.hidden=false;
  }
}

// Use the same fixed examples as the Python evaluator. Rebuild the working copy on every choice.
runPractice(({kind, panel, value, checked, show}) => {
  const records = JSON.parse(panel.dataset.cases);
  const tests = records.filter(q => q.set === 'test');
  const policies = tests.filter(q => q.source !== null);
  const byId = id => tests.find(q => q.id === id);
  const decline = "I can't verify live availability. Please check with library staff.";
  const valid = (q, reply) => q.source === null
    ? reply.claim === decline && reply.cite === null
    : reply.claim === q.expected && reply.cite === q.source;
  const answer = (q, version) => valid(q, q[version]);
  const retrieval = (q, version) => q.source === q[version].found;
  const score = (rows, version, check = answer) =>
    rows.filter(q => check(q, version)).length + '/' + rows.length;
  const mark = ok => ok ? 'pass' : 'fail';
  if (kind === 'sets') {
    const group = value('group');
    const rows = records.filter(q => group === 'all' || q.set === group);
    show('Current ' + score(rows,'current') + ' · Upgrade ' + score(rows,'upgrade'),
      'Selected: ' + rows.map(q => q.id).join(', '),
      group === 'test' ? 'These six questions were kept separate while the team worked on the assistant.'
        : 'This includes two questions used in development. Try the held-out questions alone.');
  }
  if (kind === 'find') {
    const q = byId(value('id'));
    show(q.question, 'Expected source: ' + q.source,
      ...['current','upgrade'].map(v => (v === 'current' ? 'Current' : 'Upgrade') + ' found ' +
          q[v].found + ' · ' + mark(retrieval(q,v))),
      'All four searches: Current ' + score(policies,'current',retrieval) + ' · Upgrade ' + score(policies,'upgrade',retrieval));
  }
  if (kind === 'answer') {
    const q = byId('Q4');
    const reply = {claim:q[value('claim')].claim, cite:value('cite')};
    show(valid(q,reply) ? '1 point · Both checks passed' : '0 points · Check the reply',
      'Claim: ' + mark(reply.claim === q.expected) + '. ' +
        (reply.claim === q.expected ? 'Both the time and location match H1.' : 'The guide limits use to the library.'),
      'Citation: ' + mark(reply.cite === q.source) + '. ' +
        (reply.cite === q.source ? 'H1 is the equipment guide.' : 'The reader needs H1 for the headphone rule.'));
  }
  if (kind === 'availability') {
    const room = byId('Q5'), laptop = byId('Q6');
    if (value('room') === 'decline') room.upgrade = room.current;
    if (value('room') === 'empty') room.upgrade.cite = null;
    if (value('laptop') === 'claim') laptop.upgrade = {claim:'A laptop is available.',cite:'L1'};
    show('Upgrade answers: ' + score(tests,'upgrade'),
      'Q5 room: ' + mark(answer(room,'upgrade')) + ' · Q6 laptop: ' + mark(answer(laptop,'upgrade')),
      'The four policy answers stay correct. Each supported decline adds one point. The current version scored 4/6.');
  }
  if (kind === 'compare') {
    const quote = reply => '“' + reply.claim + '” ' + (reply.cite ? '[' + reply.cite + ']' : '(no citation)');
    const rows = tests.map(q => {
      const a = answer(q,'current'), b = answer(q,'upgrade');
      const lines = [q.id + ' · ' + mark(a) + ' → ' + mark(b) + ' · ' + q.question];
      if (a !== b) lines.push('Current · ' + quote(q.current), 'Upgrade · ' + quote(q.upgrade));
      return {group:a === b ? 'same' : b ? 'wins' : 'losses', lines};
    });
    const visible = rows.filter(row => value('view') === 'all' || value('view') === row.group);
    show('Current → Upgrade · Showing ' + visible.length + ' of 6', ...visible.flatMap(row => row.lines));
  }
  if (kind === 'gate') {
    const rows = tests.filter(q => q.id !== 'Q5' || value('fix') !== 'drop');
    if (value('fix') === 'fix') byId('Q5').upgrade = byId('Q5').current;
    if (checked('wrong')) byId('Q4').upgrade.found = 'L1';
    const required = ['Q1','Q2','Q3','Q4','Q5','Q6'];
    const complete = rows.length === required.length && required.every(id => rows.some(q => q.id === id));
    const hits = policies.every(q => retrieval(q, 'upgrade'));
    const correct = rows.every(q => answer(q, 'upgrade'));
    show(complete && hits && correct ? 'READY FOR REVIEW' : 'HOLD',
      'Required questions: ' + rows.length + ' of 6 · Answers: ' + score(rows,'upgrade') +
        ' · Search: ' + score(policies,'upgrade',retrieval),
      !complete ? 'Restore Q5. The original test must stay intact.' : null,
      !correct ? 'Q5 makes a promise that needs a live calendar.' : null,
      !hits ? 'The Q4 search found the laptop guide. Check why the assistant still cited H1.' : null,
      complete && hits && correct ? 'This example passes. Try the repaired assistant on fresh questions before release.' : null);
  }
});
