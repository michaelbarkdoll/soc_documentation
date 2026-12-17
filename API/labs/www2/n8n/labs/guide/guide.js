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
  label.textContent=pre.dataset.label || (code.classList.contains('language-json')?'JSON':code.textContent.includes('{{')?'Expression':'Example');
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
// Step 1 is common to every path. Keep the selected path for this visit,
// even while the shared example is on screen. No persistent storage is needed.
let mode=null, step=1;
function go(oldPage){
  const hash=location.hash.slice(1);
  const m=hash.match(/^(browser|windows|wsl|alma|macos)-([1-7])$/);
  const chooser=hash.match(/^choose(?:-([2-7]))?$/);
  if (oldPage && !m && !chooser && hash && !['start','top','main'].includes(hash))return;
  if (oldPage && (hash==='top'||hash==='main'))return;
  step=m?Number(m[2]):1;
  if(m)mode=m[1];
  const navMode=mode||'browser';
  const active=step===1?'browser':navMode;
  const destination=chooser?.[1]||'2';
  first('#choose').textContent='Choose your path for Step '+destination;
  all('.choices a').forEach(a=>a.setAttribute('href',a.hash.replace(/-\d$/, '-'+destination)));
  first('#switch-tip').hidden=destination==='2';
  const destinationStep=chooser?Number(destination):step;
  for(const link of all('.links a[data-switch], .path a[data-switch]')){
    link.href=destinationStep>2?'#choose-'+destinationStep:'#choose';
  }
  const reminder=first('#chosen-path');
  reminder.hidden=!mode;
  if(mode)reminder.textContent='Your step links continue with '+names[mode]+'. Choose a different path below to switch.';
  const page=pages[step-1];
  pages.forEach(p=>p.hidden=p!==page);
  all('[data-for]').forEach(el=>el.hidden=el.dataset.for!==(active==='browser'?'browser':'code'));
  all('[data-os]').forEach(el=>el.hidden=el.dataset.os!==active);
  all('[data-name]').forEach(el=>el.textContent=names[active]);
  all('[data-step]').forEach(a=>{
    const target=Number(a.dataset.step);
    a.href=target===1?'#start':mode?'#'+mode+'-'+target:target===2?'#choose':'#choose-'+target;
    if(target===step)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');
    const title=a.querySelector('[data-lesson]');
    if(title) title.textContent=!mode&&target===2?'Choose your path':pages[target-1].dataset[navMode==='browser'?'browser':'code'];
  });
  const title=page.dataset[active==='browser'?'browser':'code'];
  first('#current').textContent=title;
  first('#count').textContent='Step '+step+' of 7';
  mobile.open=false;
  if(active==='browser')page.querySelector('.experiment').append(sim);
  if(step>1){
    const name=page.querySelector('[data-name]');
    if(name)name.textContent=mode==='browser'?'Browser practice · No key needed':names[mode]+' · n8n editor';
  }
  if(oldPage || hash){
    const target=chooser?first('#choose'):page.querySelector('h1');
    target.focus({preventScroll:true});
    if(chooser)target.scrollIntoView({block:'start'});
    else if(innerWidth<865) mobile.scrollIntoView({block:'start'});
    else first('main').scrollIntoView({block:'start'});
  }
}
addEventListener('hashchange',()=>go(true));
go(false);
})();
