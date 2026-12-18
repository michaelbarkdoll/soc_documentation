(() => {
'use strict';
const all = s => [...document.querySelectorAll(s)];
const first = s => document.querySelector(s);
// Copy one shell command at a time. Preserve programs, tables and example output as blocks.
for(const pre of all('main pre')){
  const code=pre.querySelector('code');
  if(!code)continue;
  const label=pre.dataset.label || (code.matches('.language-text') && /^(?:python|docker)\s/.test(code.textContent)?'Terminal':'');
  if(!['PowerShell','Terminal','AlmaLinux shell'].includes(label))continue;
  const lines=code.textContent.trimEnd().split(/\r?\n/).filter(line=>line.trim());
  if(lines.length<=1 || lines.some(line=>/\\$/.test(line)))continue;
  const group=document.createElement('div');
  group.className='commands';
  for(const [i,line] of lines.entries()){
    const block=pre.cloneNode(true);
    block.dataset.label=label+' · '+(i+1)+' of '+lines.length;
    block.querySelector('code').textContent=line;
    group.append(block);
  }
  pre.replaceWith(group);
}
for (const pre of all('main pre')) {
  const code = pre.querySelector('code');
  if (!code) continue;
  const box=document.createElement('div'), bar=document.createElement('div');
  box.className='listing';bar.className='bar';
  const copy=document.createElement('button');
  copy.className='copy';copy.type='button';copy.innerText='Copy';
  const label=document.createElement('span');
  const command=pre.closest('.commands');
  function showCopyState(state){
    copy.innerText=state;
    if(command)copy.setAttribute('aria-label',(state==='Copy'?'Copy command':state)+' · '+pre.dataset.label);
  }
  showCopyState('Copy');
  label.textContent=pre.dataset.label || (code.classList.contains('language-python')?'Python code':/^(?:python|docker)\s/m.test(code.textContent)?'Terminal':'Expected output');
  copy.addEventListener('click',async()=>{
    try{
      await navigator.clipboard.writeText(code.textContent.trimEnd());
      showCopyState('Copied');
    }catch{
      const selection=getSelection(), range=document.createRange();
      range.selectNodeContents(code);selection.removeAllRanges();selection.addRange(range);
      showCopyState('Selected · copy with Ctrl+C or ⌘C');
    }
    setTimeout(()=>showCopyState('Copy'),3000);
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
  question.querySelector('[role=status]').textContent=ok?'Correct. '+question.dataset.answer:'Try once more. '+button.dataset.hint;
});
const commands=all('main code').filter(el=>!el.closest('details pre[data-label$=".py"]')).map(el=>[el,el.textContent]).filter(([,text])=>/(?<![\w./\\])python (?=[a-z_]+\.py\b|-m )/m.test(text));
// Scrolling must not replace the step a student can bookmark or reload.
for (const link of all('a[href="#top"],a[href="#main"]')) {
  link.addEventListener('click',event=>{
    if(event.button!==0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)return;
    event.preventDefault();
    revisit(first(link.hash));
  });
}
let mode='browser', step=1;
function go(oldPage){
  const hash=location.hash.slice(1);
  const m=hash.match(/^(browser|windows|wsl|alma|macos)-([1-7])$/);
  // Legacy anchors still need a single visible lesson on a fresh page.
  if (oldPage && !m && hash && !['start','choose'].includes(hash))return;
  step=m?Number(m[2]):1;
  mode=m?m[1]:'browser';
  const python=mode==='windows'?'.\\.venv\\Scripts\\python.exe':'.venv/bin/python';
  commands.forEach(([el,text])=>el.textContent=text.replace(/(?<![\w./\\])python (?=[a-z_]+\.py\b|-m )/gm,python+' '));
  const page=pages[step-1];
  pages.forEach(p=>p.hidden=p!==page);
  all('[data-for]').forEach(el=>el.hidden=el.dataset.for!==(mode==='browser'?'browser':'code'));
  all('[data-os]').forEach(el=>el.hidden=el.dataset.os!==mode);
  all('[data-name]').forEach(el=>el.textContent=names[mode]);
  all('[data-step]').forEach(a=>{
    const target=Number(a.dataset.step);
    a.href=target===1?'#start':'#'+mode+'-'+target;
    if(target===step)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');
    const title=a.querySelector('[data-lesson]');
    if(title) title.textContent=pages[target-1].dataset[mode==='browser'?'browser':'code'];
  });
  const title=page.dataset[mode==='browser'?'browser':'code'];
  first('#current').textContent=title;
  first('#count').textContent='Step '+step+' of 7';
  mobile.open=false;
  if(mode==='browser')page.querySelector('.experiment').append(sim);
  if(step>1){
    const name=page.querySelector('[data-name]');
    if(name)name.textContent=mode==='browser'?'Browser practice · No key needed':names[mode]+' · Python project';
  }
  if(!oldPage && (hash==='top'||hash==='main')){
    revisit(first('#'+hash));
  } else if(oldPage || hash){
    const target=hash==='choose'?first('#choose'):page.querySelector('h1');
    target.focus({preventScroll:true});
    if(hash==='choose')target.scrollIntoView({block:'start'});
    else if(innerWidth<865) mobile.scrollIntoView({block:'start'});
    else first('main').scrollIntoView({block:'start'});
  }
}
addEventListener('hashchange',()=>go(true));
go(false);
})();
