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


const practiceTickets = [{"id": 1, "thread": 1, "text": "The library printer is stuck.", "label": "Printing"}, {"id": 2, "thread": 2, "text": "DawgNet drops every minute.", "label": "Network"}, {"id": 3, "thread": 3, "text": "I forgot my DawgTag.", "label": "Accounts"}, {"id": 4, "thread": 4, "text": "The tray needs paper.", "label": "Printing"}, {"id": 5, "thread": 5, "text": "The dorm wifi is slow.", "label": "Network"}, {"id": 6, "thread": 6, "text": "How do I reset my password?", "label": "Accounts"}, {"id": 7, "thread": 7, "text": "The printer made a blank page.", "label": "Printing"}, {"id": 8, "thread": 8, "text": "How do I join DawgNet?", "label": "Network"}, {"id": 9, "thread": 9, "text": "Where can I find my DawgTag?", "label": "Accounts"}, {"id": 10, "thread": 10, "text": "There is a paper jam in the lab.", "label": "Printing"}, {"id": 11, "thread": 11, "text": "The internet is down upstairs.", "label": "Network"}, {"id": 12, "thread": 12, "text": "My login is locked.", "label": "Accounts"}, {"id": 13, "thread": 13, "text": "Which printer has color ink?", "label": "Printing"}, {"id": 14, "thread": 14, "text": "DawgNet vanished from the list.", "label": "Network"}, {"id": 15, "thread": 15, "text": "My DawgTag expired.", "label": "Accounts"}, {"id": 16, "thread": 16, "text": "Can you refill the paper?", "label": "Printing"}, {"id": 17, "thread": 17, "text": "Is wifi available outside?", "label": "Network"}, {"id": 18, "thread": 18, "text": "My NetID is locked.", "label": "Accounts"}, {"id": 19, "thread": 1, "text": "That printer is still stuck.", "label": "Printing"}, {"id": 20, "thread": 2, "text": "DawgNet dropped again.", "label": "Network"}, {"id": 21, "thread": 3, "text": "I still need help with my DawgTag.", "label": "Accounts"}];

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

// The browser and Python paths fit the same small adapter from the local practice tickets.
const ticketModel = (() => {
  const labels=["Printing","Network","Accounts"];
  const vocab=["printer","paper","wifi","internet","login","password","dawgnet","dawgtag"];
  const base=labels.map((_,i)=>vocab.map((w,j)=>Math.floor(j/2)===i?2:0));
  function vector(text){
    const present=new Set(text.toLowerCase().match(/[a-z]+/g)||[]);
    return vocab.map(w=>Number(present.has(w)));
  }
  const trainRows=practiceTickets.filter(row=>row.thread<=6);
  const validRows=practiceTickets.filter(row=>row.thread>6&&row.thread<=12);
  const testRows=practiceTickets.filter(row=>row.thread>12);
  const dot=(row,x)=>row.reduce((a,w,i)=>a+w*x[i],0);
  function score(x,adapter){
    const hidden=adapter?adapter.A.map(row=>dot(row,x)):[];
    return base.map((row,i)=>dot(row,x)+(adapter?dot(adapter.B[i],hidden):0));
  }
  function predict(text,adapter=null){
    const x=vector(text),z=score(x,adapter),best=Math.max(...z);
    return {label:labels[z.indexOf(best)],z,terms:vocab.filter((w,j)=>x[j]),tie:z.filter(v=>v===best).length>1};
  }
  function fit(rank,steps=60){
    const A=[[.1,-.1,.1,-.1,.1,-.1,.1,-.1],[.1,.1,-.1,.1,-.1,-.1,.1,.1]].slice(0,rank);
    const B=labels.map(()=>Array(rank).fill(0));
    const zeros=m=>m.map(row=>row.map(()=>0));
    for(let t=0;t<steps;t++){
      const dA=zeros(A),dB=zeros(B);
      for(const ticket of trainRows){
        const x=vector(ticket.text),h=A.map(row=>dot(row,x)),z=score(x,{A,B});
        const exp=z.map(v=>Math.exp(v-Math.max(...z))),sum=exp.reduce((a,b)=>a+b);
        const err=exp.map((a,i)=>a/sum-Number(labels[i]===ticket.label));
        for(let k=0;k<rank;k++){
          let change=0;
          for(let i=0;i<labels.length;i++){
            dB[i][k]+=err[i]*h[k];
            change+=err[i]*B[i][k];
          }
          for(let j=0;j<x.length;j++) dA[k][j]+=change*x[j];
        }
      }
      function apply(m,delta){
        m.forEach((row,i)=>row.forEach((v,j)=>row[j]=v-.5*delta[i][j]/trainRows.length));
      }
      apply(A,dA); apply(B,dB);
    }
    return {A,B};
  }
  const misses=(rows,a)=>rows.filter(t=>predict(t.text,a).label!==t.label);
  const count=(rows,a)=>rows.length-misses(rows,a).length;
  const trained=[null,fit(1),fit(2)];
  const chosen=count(validRows,trained[1])>=count(validRows,trained[2])?1:2;
  return {predict,fit,misses,count,trainRows,validRows,testRows,trained,chosen,labels};
})();

runPractice(({kind,el,value,checked,show,action,result,panel})=>{
  const m=ticketModel, sample="My DawgTag stopped working.";
  const points=pred=>pred.z.map((v,i)=>m.labels[i]+" "+v.toFixed(v!==0&&Math.abs(v)<.005?4:2)).join(" · ");
  function bar(label,count,n){
    const line=document.createElement("div"); line.className="measure";
    const name=document.createElement("span"); name.textContent=label;
    const meter=document.createElement("meter"); meter.max=n;meter.value=count;meter.setAttribute("aria-label",label+" correct");
    const total=document.createElement("strong"); total.textContent=count+"/"+n;
    line.append(name,meter,total); result.append(line);
  }
  if(kind==="base"){
    const pred=m.predict(value("message"));
    show("Predicted team · "+pred.label,points(pred),"Recognized words: "+(pred.terms.join(", ")||"none"),
       pred.tie?"The highest scores tie. This program picks the first team in the tie. Check the ticket before accepting it.":"The team with the most points wins.");
  }
  if(kind==="split"){
    const byThread=value("group")==="thread";
    const bucket=t=>{const num=byThread?t.thread:t.id;return num<=6?"training":num<=12?"validation":"test";};
    const rows=practiceTickets.filter(t=>t.thread===1);
    const seen=new Set(practiceTickets.filter(t=>bucket(t)==="training").map(t=>t.thread));
    const repeated=practiceTickets.filter(t=>bucket(t)!=="training"&&seen.has(t.thread));
    show(repeated.length?repeated.length+" follow-ups cross the split":"Every thread stays together",
      ...rows.map(t=>"Ticket "+t.id+" → "+bucket(t)+" · "+t.text),
      ["training","validation","test"].map(k=>practiceTickets.filter(t=>bucket(t)===k).length+" "+k).join(" · "),
      repeated.length?"The final test includes replies to messages used in training. Try grouping by thread.":"The final test uses conversations the model has never trained on.");
  }
  if(kind==="fit"){
    const steps=Number(value("steps")),a=m.fit(1,steps),pred=m.predict(sample,a);
    show(steps+" updates · "+pred.label,points(pred),steps===0?"All adapter corrections start at zero.":"The adapter changed scores. The original table is untouched.");
    bar("Training",m.count(m.trainRows,a),m.trainRows.length);
  }
  if(kind==="rank"){
    const r=Number(value("rank")),a=m.trained[r];
    show(r?"Rank "+r+" · "+(r*11)+" trainable numbers":"Original · no adapter",
        "Validation uses six tickets from separate conversations. The test set stays closed.",
        r===0?"Compare both adapters against this starting point.":r===m.chosen?"This is the choice under the stated rule.":"Compare accuracy first, then count the trainable numbers.");
    for(let k=0;k<3;k++)bar(k?"Rank "+k:"Original",m.count(m.validRows,m.trained[k]),m.validRows.length);
    const wrong=m.misses(m.validRows,a).map(t=>t.id);
    const note=document.createElement("p"); note.textContent="Missed by your selection: "+(wrong.join(", ")||"none"); result.append(note);
  }
  if(kind==="reload"){
    if(action==="save")panel.dataset.copy=JSON.stringify(m.trained[m.chosen]);
    if(action==="load"&&panel.dataset.copy)panel.dataset.use="yes";
    if(action==="off")panel.dataset.use="no";
    el("load").disabled=!panel.dataset.copy;
    el("off").disabled=panel.dataset.use!=="yes";
    const enabled=panel.dataset.use==="yes";
    const pred=m.predict(value("example"),enabled?JSON.parse(panel.dataset.copy):null);
    show((enabled?"Adapter on":"Original only")+" · "+pred.label,points(pred),
      enabled?"The page rebuilt the adapter from its saved numbers. Disable it to recover the original result.":
      panel.dataset.copy?"A copy is ready to load again. The original weights stayed fixed.":"Save a copy of the trained adapter here, then load it.");
  }
  if(kind==="test"){
    if(action==="open")panel.dataset.revealed="yes";
    el("decision").disabled=!panel.dataset.revealed;
    if(!panel.dataset.revealed){show("Test set closed","The selection rule chose rank "+m.chosen+" on validation. Run the final test to check new conversations.");return;}
    const adapter=m.trained[m.chosen];
    const mistakes=m.misses(m.testRows,adapter);
    show("Held-out results · rank "+m.chosen,
      ...mistakes.map(t=>"Ticket "+t.id+" · “"+t.text+"” went to "+m.predict(t.text,adapter).label+". Expected "+t.label+"."));
    bar("Original",m.count(m.testRows,null),m.testRows.length);
    bar("With adapter",m.count(m.testRows,adapter),m.testRows.length);
    const note=document.createElement("p");
    note.textContent=value("decision")==="review"?"Keep a person in the loop. Save the miss for future development and collect fresh test cases.":value("decision")==="auto"?"Check the missed ticket. Six tests cannot justify automatic routing.":"Choose how you would use these results.";
    result.append(note);
  }
});
