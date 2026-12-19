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


const campusCards = [{"id": "R0", "text": "All rooms have a two-hour limit.", "url": "", "active": false, "tags": ["study", "room", "rooms", "group"], "note": "Fictional outdated practice note. Do not cite it.", "questions": []}, {"id": "R1", "text": "Study rooms require at least two people. Some group rooms have a two-hour daily limit and others have a four-hour daily limit. You can reserve up to two weeks ahead.", "url": "https://lib.siu.edu/about/policies/group-study-policy.php", "active": true, "tags": ["study", "room", "rooms", "group"], "questions": ["Can three of us reserve a study room for three hours?", "How far ahead can I reserve a study room?", "How many people do we need for a group study room?", "Do all study rooms have the same daily limit?", "Can I book a study room three weeks ahead?"]}, {"id": "L1", "text": "Semester laptops are first come, first served. You cannot reserve one.", "url": "https://lib.siu.edu/help/renew.php", "active": true, "tags": ["laptop", "laptops"], "questions": ["Can I reserve a semester laptop?", "Are semester laptops first come, first served?"]}, {"id": "H1", "text": "You can borrow headphones for four hours for use in the library.", "url": "https://lib.siu.edu/services/equipment.php", "active": true, "tags": ["headphones"], "questions": ["How long can I borrow headphones?", "Can I take borrowed headphones home?", "Can I take headphones home?", "How long can I use headphones?"]}];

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

runPractice(({kind,el,value,checked,show,action})=>{
  if(kind==="assistant"){
    if(action==="example") el("ask").value=value("example");
    const norm=s=>s.trim().toLowerCase().replace(/\?$/,"").trim().split(/\s+/).join(" ");
    const match=campusCards.find(c=>c.active&&c.questions.some(q=>norm(q)===norm(value("ask"))));
    if(match) show("Supported by "+match.id,match.text+" ["+match.id+"]");
    else show("No reviewed match","I don’t have a source for that question. Please check with library staff.");
  }
  if(kind==="search"){
    const q=el("query").selectedOptions[0].textContent.toLowerCase().match(/[a-z]+/g);
    const cards=[["R1","study room rooms group"],["L1","laptop laptops"],["H1","headphones"]];
    const scores=cards.map(([id,words])=>[id,words.split(" ").filter(w=>q.includes(w))]);
    const best=Math.max(...scores.map(x=>x[1].length));
    show(best?"Best match · "+scores.find(x=>x[1].length===best)[0]:"No topic match · ask for the item",
      ...scores.map(([id,words])=>id+" · "+words.length+(words.length===1?" point":" points")+(words.length?" · "+words.join(", "):"")));
  }
  if(kind==="filter"){
    const active=checked('active');
    const old=value('order')==='old';
    show(active||!old?"R1 · it depends on the room type":"R0 · the retired note gives the wrong limit",
      "Eligible cards: "+(active?"R1":old?"R0, R1":"R1, R0"),
      active?"R0 was removed before the choice. Try reversing the order.":"The first match wins the tie. Change the order and check the result.");
  }
  if(kind==="bounds"){
    const replies={
      limit:["Answer from R1","Three hours can fit in a four-hour room if available. The group needs at least two people."],
      today:["Check the calendar","R1 describes the rules. I can’t see today’s bookings. Check the library’s reservation page."],
      ahead:["Answer from R1","The advance window is two weeks. Three weeks is too early."],
      book:["Hand off to the student","I can explain the guidelines. Only the reservation system can confirm a booking."]};
    show(...replies[value("question")]);
  }
  if(kind==="exam"){
    let answered=0,correct=0;
    const tips=["Use L1 for the laptop rule.","Check the location limit in H1.","R0 is retired. Check the room type in R1.","A borrowing policy is not a stock count."];
    const notes=["no","no","yes","unknown"].map((v,i)=>{
      const current=value("answer"+i);
      if(!current)return null;
      answered++;
      if(v===current){correct++;return (i+1)+" · Supported";}
      return (i+1)+" · "+tips[i];
    });
    show(correct+" of 4 supported · "+answered+" answered",...notes,correct===4?"Ready to explain your decisions. Which one needs live information?":null);
  }
});
