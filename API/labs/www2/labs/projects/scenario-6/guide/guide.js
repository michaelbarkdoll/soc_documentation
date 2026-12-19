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

// The clock and reply ledger are local to each experiment. No timers or network calls.
runPractice(({kind,value,checked,show}) => {
  function batch(count, workers, version, route = true) {
    const free = Array(workers).fill(0);
    const work = version === 'v2' ? 3 : 2;
    const rows = [];
    for (let i = 1; i <= count; i++) {
      const worker = route ? free.indexOf(Math.min(...free)) : 0;
      const wait = free[worker];
      const end = wait + work;
      free[worker] = end;
      rows.push({id:'R' + String(i).padStart(2,'0'), worker:worker+1, wait, work, end});
    }
    const met = rows.filter(row => row.end <= 4).length;
    const last = Math.max(...free);
    const lines = free.map((_,i) => {
      const jobs = rows.filter(row=>row.worker === i+1).map(row=>row.id+' at '+row.end+'s');
      return 'W'+(i+1)+' · '+(jobs.length ? jobs.join(' → ') : 'idle');
    });
    return {rows, met, last, lines};
  }
  function probe(test, limit, unique) {
    const events = {busy:[429,200],overload:[429,429,429,200],invalid:[400,200],timeout:['timeout',200]};
    const trace = [], posted = [];
    for (const status of events[test]) {
      if ((status === 200 || status === 'timeout') && (!unique || !posted.includes('R07'))) posted.push('R07');
      trace.push(status);
      if (trace.length >= limit || ![429,'timeout'].includes(status)) break;
    }
    return {trace,posted,confirmed:trace.at(-1) === 200};
  }
  if (kind === 'trace') {
    const row=batch(6,1,'v1').rows[Number(value('request'))-1];
    show(row.id+' · '+row.end+' seconds · '+(row.end<=4?'on time':'late'),
      '0s · Received '+row.id+'. It joins the queue.',
      row.wait+'s · W1 starts work on '+row.id+'.',
      row.end+'s · W1 finishes '+row.id+'.',
      'Latency = '+row.wait+'s waiting + '+row.work+'s working.');
  }
  if (kind === 'queue') {
    const q=batch(6,Number(value('workers')),'v1',value('route')==='next');
    show(q.met+' of 6 on time · last reply at '+q.last+'s',...q.lines,
      'R05 waited '+q.rows[4].wait+'s and finished at '+q.rows[4].end+'s.');
  }
  if (kind === 'retry' || kind === 'once') {
    const retry=kind==='retry';
    const test=retry ? value('case') : 'timeout';
    const limit=retry ? Number(value('limit')) : 3;
    const report=probe(test,limit,!retry && checked('unique'));
    const posts=report.posted.length;
    const why=report.confirmed ? 'The caller got confirmation.' :
      test==='invalid'?'Stop and correct the request.':'Stop at the attempt limit. Ask staff to check R07.';
    show('R07 · '+report.trace.join(' → '),
      'Attempts used: '+report.trace.length+' of '+limit+'. Replies posted: '+posts+'.',why,
      posts>1?'The first reply arrived even though its confirmation went missing. The student sees two copies.':
      test==='timeout' && report.confirmed?'The second attempt found R07 in the list. No second post was needed.':null);
  }
  if (kind === 'release') {
    const version=value('version');
    const q=batch(6,3,version);
    show(version+' · '+q.met+' of 6 on time · '+(q.met===6?'PASS':'FAIL'),...q.lines,
      version==='v2'?'Each reply takes 3s. The second group misses the target.':'Each reply takes 2s. Both groups finish within 4s.');
  }
  if (kind === 'shift') {
    const q=batch(8,Number(value('workers')),value('version'));
    const r=probe(value('case'),3,true);
    const ok=q.met===8 && r.confirmed && r.posted.length===1;
    show((ok?'READY':'HOLD')+' · '+q.met+' of 8 on time · last reply at '+q.last+'s',
      ...q.lines,'Separate R07 test: '+r.trace.join(' → ')+'. Replies posted: '+r.posted.length+'.',
      q.met<8?'The queue missed the four-second target. Test the version and worker count separately.':
      !r.confirmed?'The queue passes, but the separate test never confirms a reply. Keep the service on hold.':
      'Both checks pass for this simulated rush. Record the version, worker count and delivery result.');
  }
});
