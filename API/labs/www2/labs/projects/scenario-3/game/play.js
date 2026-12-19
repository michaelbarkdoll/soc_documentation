"use strict";
const byId = id => document.getElementById(id);
const svg = (parent, tag, attrs) => {
  const e = document.createElementNS("http://www.w3.org/2000/svg",tag);
  for(const [key,value] of Object.entries(attrs)) e.setAttribute(key,value);
  byId(parent).append(e); return e;
};
for(let i=1;i<68;i++){
  const x=(i*193)%797, y=(i*i*83)%236;
  if(Math.abs(x-638)<50 && Math.abs(y-110)<50)continue;
  svg("stars","circle",{cx:x,cy:y,r:1+i%3/2,fill:"#fffceb",opacity:.3+i%5/10});
}
const x=i=>100+i*100, y=i=>330-(i%2)*18;
for(let i=0;i<=6;i++){
  const dark=[2,5].includes(i);
  svg("pads","ellipse",{cx:x(i),cy:y(i)+6,rx:42,ry:15,fill:"#092432"});
  svg("pads","ellipse",{cx:x(i),cy:y(i),rx:42,ry:15,fill:dark?"#11283d":"#a5e9b4",stroke:dark?"#e4ced2":"#d8ffbb","stroke-width":2,"stroke-dasharray":dark?"6 6":"none"});
  svg("pads","text",{x:x(i),y:y(i)+7,"text-anchor":"middle",fill:dark?"#fff":"#102632","font-size":21,"font-weight":700}).textContent=dark?i+" ×":i;
}
const versions={
  original:{glow:true,input:"controller"},
  preset:{glow:false,input:"keyboard"},
  repair:{glow:false,input:"controller"}
};
let settings, state;
function draw(){
  const display={
    menu:["Marsh crossing","Firefly Relay","Press Start to play"],
    playing:["Jump over 2 and 5","Pad "+state.position+" / 6","Hop 1 or leap 2"],
    lost:["Try again","Dark water","Press Start"],
    won:["Shore reached","Relay complete","Press Start to play again"]
  };
  byId("screen").classList.toggle("blank",state.screen==="blank");
  const [level,title,subtitle]=display[state.screen]||["","",""];
  byId("level").textContent=level;
  byId("title").textContent=title;
  byId("subtitle").textContent=subtitle;
  byId("fly").setAttribute("transform","translate("+x(state.position)+" "+(y(state.position)-43)+")");
}
function load(){
  settings=versions[document.querySelector('input[name="pick"]:checked').value];
  state=relay.scene(settings,["title"]);
  byId("settings").textContent=(settings.glow?"Glow on":"Glow off")+" · "+settings.input;
  byId("menu").textContent=state.screen==="blank"?"Fail · blank screen":"Pass · title visible";
  byId("pad").textContent="Untested";
  byId("notice").textContent=state.log+" Try Pad · Start.";
  draw();
}
function press(device,button){
  const event=relay.input(settings,device,button);
  state=relay.update(state,event);
  if(device==="pad"&&button==="Start") byId("pad").textContent=event==="start"?"Pass · start event":"Fail · ignored";
  byId("notice").textContent=event==="ignored"?"Controller ignored. Try keyboard Start.":state.screen==="blank"?"Input received. The menu is still missing.":state.log;
  draw();
}
document.querySelectorAll('input[name="pick"]').forEach(el=>el.addEventListener("change",load));
for(const [id,key] of Object.entries({start:"Start",hop:"A",leap:"B"})) byId(id).onclick=()=>press("pad",key);
byId("keyboard").onclick=()=>press("keyboard","Start");
document.addEventListener("keydown",e=>{
  if(e.target.matches("button,input")||e.altKey||e.ctrlKey||e.metaKey||e.repeat)return;
  if(["Enter","1","2"].includes(e.key))press("keyboard",{Enter:"Start","1":"A","2":"B"}[e.key]);
});
let attached=null,held=new Set();
function poll(){
  let pad;
  try{pad=navigator.getGamepads()[attached]}catch{return}
  if(!pad)return;
  for(const [i,name] of [[9,"Start"],[0,"A"],[1,"B"]]){
    if(pad.buttons[i]?.pressed){if(!held.has(i))press("pad",name);held.add(i)}
    else held.delete(i);
  }
  requestAnimationFrame(poll);
}
window.addEventListener("gamepadconnected",e=>{
  if(e.gamepad.mapping==="standard"&&attached===null){attached=e.gamepad.index;poll()}
});
window.addEventListener("gamepaddisconnected",e=>{if(e.gamepad.index===attached){attached=null;held.clear()}});
load();
