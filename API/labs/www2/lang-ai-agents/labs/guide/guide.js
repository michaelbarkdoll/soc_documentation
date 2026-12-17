(() => {
'use strict';
const all = s => [...document.querySelectorAll(s)];
const first = s => document.querySelector(s);
for (const pre of all('main pre')) {
  const code = pre.querySelector('code');
  if (!code) continue;
  const box=document.createElement('div'), bar=document.createElement('div');
  box.className='listing';bar.className='bar';
  const copy=document.createElement('button');
  copy.className='copy';copy.type='button';copy.innerText='Copy';
  const label=document.createElement('span');
  label.textContent=pre.dataset.label || (code.classList.contains('language-python')?'Python':/^python\s/m.test(code.textContent)?'Terminal':'Example');
  copy.addEventListener('click',async()=>{
    try{
      await navigator.clipboard.writeText(code.textContent.trimEnd());
      copy.innerText='Copied';
    }catch{
      const selection=getSelection(), range=document.createRange();
      range.selectNodeContents(code);selection.removeAllRanges();selection.addRange(range);
      copy.innerText='Selected · copy with Ctrl+C or ⌘C';
    }
    setTimeout(()=>{copy.innerText='Copy'},3000);
  });
  bar.append(label,copy);pre.before(box);box.append(bar,pre);pre.tabIndex=0;
}
function revisit(el){
  el.tabIndex=-1;el.focus({preventScroll:true});el.scrollIntoView({block:'start'});
}
// Scrolling within a lesson must not replace its shareable path and step.
for(const link of all('a[href="#top"], a[href="#main"]')){
  link.addEventListener('click',event=>{
    if(event.ctrlKey||event.shiftKey||event.metaKey||event.altKey)return;
    event.preventDefault();
    if(link.hash==='#top'){
      first('header').focus({preventScroll:true});
      window.scrollTo(0,0);
    }else revisit(first('#main'));
  });
}
for(const button of all('.reread'))button.addEventListener('click',()=>revisit(button.closest('article').querySelector('.task')));
first('.jump-start')?.addEventListener('click',()=>revisit(first('#first-run')));
const sim=first('#sim');
if (!sim) return;
const pages=all('[data-page]'),question=first('.quiz'),mobile=first('.mobile');
const names={browser:'Offline local Browser',windows:'Windows 11',wsl:'AlmaLinux 9 in WSL 2',alma:'AlmaLinux 9 desktop',macos:'macOS'};
for(const button of question.querySelectorAll('button')) button.addEventListener('click',()=>{
  const ok=button.dataset.right==='1';
  question.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  question.querySelector('[role=status]').textContent=ok?'Correct. '+question.dataset.answer:'Try once more. '+question.dataset.hint;
});
const commands=all('main code').filter(el=>!el.closest('details pre[data-label$=".py"]')).map(el=>[el,el.textContent]).filter(([,text])=>/(?<![\w./\\])python (?=[a-z_]+\.py\b|-m )/m.test(text));
let mode='', step=1;
const pickHash=k=>k<=2?'#choose':'#choose-'+k;
const chooser=first('#choose');
const pickerLinks=all('[data-choice]');
const sectionLinks=all('[data-step]');
// The chooser is part of the shared first page, even when changing paths later.
const outline=['','Choose browser or Python','Inspect the example','Try a change','Check the result','Compare outcomes','Show your work'];
function go(oldPage){
  const hash=location.hash.slice(1);
  const m=hash.match(/^(browser|windows|wsl|alma|macos)-([1-7])$/);
  const picking=hash.match(/^choose(?:-([2-7]))?$/);
  step=m?Number(m[2]):1;
  if(m)mode=m[1];
  const destination=picking&&picking[1]?Number(picking[1]):2;
  const shared=step===1;
  const browser=shared||mode==='browser';
  chooser.textContent='Choose your path for Step '+destination;
  first('[data-resume]').hidden=destination===2;
  first('[data-resume-label]').textContent='resume Step '+destination;
  for(const a of pickerLinks)a.href='#'+a.dataset.choice+'-'+destination;
  for(const a of all('[data-change]'))a.href=pickHash(step);
  const start=mode?'#'+mode+'-1':'#start';
  first('[data-start]').href=start;
  const resume=first('[data-selected]');
  resume.hidden=!mode;
  if(mode){
    resume.href='#'+mode+'-2';
    resume.textContent='Continue to Step 2 · '+names[mode]+' →';
  }
  const python=mode==='windows'?'.\\.venv\\Scripts\\python.exe':'.venv/bin/python';
  commands.forEach(([el,text])=>el.textContent=text.replace(/(?<![\w./\\])python (?=[a-z_]+\.py\b|-m )/gm,python+' '));
  const page=pages[step-1];
  pages.forEach(p=>p.hidden=p!==page);
  all('[data-for]').forEach(el=>el.hidden=el.dataset.for!==(browser?'browser':'code'));
  all('[data-os]').forEach(el=>el.hidden=el.dataset.os!==mode);
  all('[data-name]').forEach(el=>el.textContent=names[mode]);
  sectionLinks.forEach(a=>{
    const target=Number(a.dataset.step);
    a.href=target===1?start:mode?'#'+mode+'-'+target:pickHash(target);
    if(target===step)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');
    const title=a.querySelector('[data-lesson]');
    if(title) title.textContent=target===1?pages[0].dataset.browser:mode?pages[target-1].dataset[mode==='browser'?'browser':'code']:outline[target-1];
  });
  const title=page.dataset[browser?'browser':'code'];
  first('#current').textContent=title;
  first('#count').textContent='Step '+step+' of 7';
  mobile.open=false;
  if(browser)page.querySelector('.experiment').append(sim);
  if(step>1){
    const name=page.querySelector('[data-name]');
    if(name)name.textContent=mode==='browser'?'Browser practice · No key needed':names[mode]+' · Python project';
  }
  if(hash==='main')revisit(first('main'));
  else if(hash==='top')window.scrollTo(0,0);
  else if(oldPage || hash){
    const target=picking?chooser:page.querySelector('h1');
    target.focus({preventScroll:true});
    if(picking)target.scrollIntoView({block:'start'});
    else if(innerWidth<865) mobile.scrollIntoView({block:'start'});
    else first('main').scrollIntoView({block:'start'});
  }
}
// Repeated navigation to the same hash does not trigger hashchange.
document.addEventListener('click',event=>{
  const a=event.target.closest('a');
  if(!a||event.defaultPrevented||event.ctrlKey||event.shiftKey||event.metaKey||event.altKey)return;
  if(a.hash && a.href===location.href){event.preventDefault();go(true);}
});
addEventListener('hashchange',()=>go(true));
go(false);
})();
