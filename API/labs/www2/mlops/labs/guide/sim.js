/* SIU Campus Inference Service. Deterministic browser exercises.
   This file has no network clients. The only historical data is the labeled SIU example.
   The JS classifier mirrors common/inference.py, with a synthetic local training set.
*/
(() => {
  'use strict';
  const root = document.getElementById('sim');
  if (!root) return;
  const n = Number(root.dataset.scenario);
  if (!Number.isInteger(n) || n < 0 || n > 9) return;
  const html = x => String(x).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const select = (key, name, choices, wide = false) =>
    '<label' + (wide ? ' class="sm-wide"' : '') + '>' + name +
    '<select data-key="'+key+'">' + choices.map((x,i) => '<option value="'+i+'">'+html(x)+'</option>').join('') + '</select></label>';
  const toggle = (key, name, checked=true) => '<label class="sm-toggle"><input type="checkbox" data-key="'+key+'"'+(checked?' checked':'')+'>'+name+'</label>';
  const action = (key, name, primary=false) =>
    '<button type="button" data-do="'+key+'"'+(primary ? ' class="primary"' : '')+'>'+name+'</button>';
  const heading = text => '<h3>'+text+'</h3>';
  const panel = (name, body) => '<div class="sm-panel">'+heading(name)+body+'</div>';
  const p = x => '<p>'+x+'</p>';
  const code = x => '<code>'+html(x)+'</code>';
  const block = x => '<pre>'+html(x)+'</pre>';
  const note = x => '<p class="sm-note">'+x+'</p>';
  const row = (label, value) => p('<span class="sm-label">'+label+'</span>'+value);
  const grid = (...items) => '<div class="sm-grid">'+items.join('')+'</div>';
  const entry = x => '<div class="sm-rule">'+x+'</div>';
  const list = items => '<ol class="sm-list">'+items.map(x => '<li>'+x+'</li>').join('')+'</ol>';
  const metric = x => '<p class="sm-metric">'+x+'</p>';
  const test = (ok, yes, no) => '<span class="'+(ok?'sm-good':'sm-danger')+'">'+(ok?yes:no)+'</span>';
  const bar = (part, offset=0, faint=false) => '<div class="sm-bar" aria-hidden="true"><i'+(faint?' class="sm-alt"':'')+
    ' style="width:'+part*100+'%;margin-left:'+offset*100+'%"></i></div>';
  const arrow = '<span class="sm-arrow" aria-hidden="true">→</span>';
  const node = (name, state='') => '<div class="sm-node '+state+'">'+(state==='done'?'✓ ':state==='current'?'Now · ':'')+name+'</div>';
  const flow = (...stages) => '<div class="sm-flow">'+stages.join(arrow)+'</div>';
  const input = key => root.querySelector('[data-key="'+key+'"]');
  const val = key => Number(input(key).value);
  const on = key => input(key).checked;
  const choose = key => input(key).selectedOptions[0].text;
  const stringify = x => JSON.stringify(x,null,2);
  const introductions=[
  "One worker handles one question at a time. The queue time is the wait before work begins. Add wait and work to get the total time to reply. The service listens at 127.0.0.1:8765.",
  "The model predicts a topic and the application looks up the answer. The timer combines those two actions. The saved SIU example shows a different task.",
  "Changing a setting edits the next build. The running one stays as it is. This simulation checks startup and readiness. You can propose an answer test here and run it in the Python project.",
  "Each worker serves one request at a time. The queue has a separate limit for requests waiting to start. A full queue refuses the next arrival.",
  "Each run has six requests. The cache keeps the most recently used answers. Changing the batch policy, capacity or key starts v1 with an empty cache.",
  "These requests are sorted by time to reply. First 10 shows the ten fastest and Last 10 the ten slowest. Inspect one request to connect its log entry with its trace.",
  "Each change runs the example again. Follow one question through every attempt. A fallback explains a failure to the student. Only an answer counts as success.",
  "Check the same 20 questions on both versions. A canary sends a small share of traffic to the proposed version. Promotion switches all traffic.",
  "The reference and the incident differ in both version and arrivals. Change one setting at a time. Queue p95 is the 19th of 20 waits sorted shortest to longest. The original alarms flag waits above 50 ms at p95 or fewer than 19 correct replies.",
  "Follow the numbered steps. The simulator keeps your progress as you move between them. Copy the Rehearsal report after shutdown. Reset or reloading clears this run."
];
  function result(title, detail, warning=false) {
    return '<div class="sm-result'+(warning?' sm-warn':'')+'">'+heading(title)+p(detail)+'</div>';
  }
  function mount(title, fields, buttons, update) {
    root.setAttribute('aria-labelledby','sim-heading');
    root.innerHTML='<div class="sim-head"><div><p class="sim-tag">Offline simulation · Illustrative metrics</p><h2 id="sim-heading">'+title+'</h2></div>'+
      action('reset','Reset')+'</div>'+p(introductions[n])+
      note('All times simulated unless labeled historical. No network calls. '+(buttons?'':'Changes update the result immediately. ')+
        'Settings carry over. Reset clears this activity.')+
      '<div class="sm-controls">'+fields+'</div>'+(buttons?'<div class="sm-actions">'+buttons+'</div>':'')+
      '<p class="sm-sr" role="status" aria-atomic="true"></p><div class="sm-output"></div>'+
      (n===8?'<label class="sm-notebook">Incident notes · for your own copy<textarea maxlength="1200" rows="5" placeholder="What triggered the alarm? Which change repaired each problem? What will you test next?"></textarea></label>'+
        note('Use fictional details only. Copy these notes separately from the report before you reset or leave the page.'):'');
    const output=root.querySelector('.sm-output');
    const status=root.querySelector('[role=status]');
    function refresh(what) {
      output.innerHTML=update(what);
      // Place the feedback by the controls even if the supporting records are several screens tall.
      const feedback=output.querySelector('.sm-result');
      output.prepend(feedback);
      if(what!=='init') status.textContent=[...feedback.children].map(el=>el.innerText).join('. ');
    }
    root.onchange=e => {
      if (e.target.matches('[data-key]:not([type="range"])')) refresh(e.target.dataset.key);
    };
    root.oninput=e => {
      if (e.target.matches('input[type="range"]')) refresh(e.target.dataset.key);
    };
    root.onclick=e=>{
      const key=e.target.closest('[data-do]')?.dataset.do;
      if (!key) return;
      if (key==='select-report') {
        const field=output.querySelector('textarea[readonly]');
        field.focus();
        field.select();
        status.textContent='Report selected. Copy the text and paste it into your notes.';
      } else if (key==='reset') {
        demos[n]();
        root.querySelector('[data-do=reset]').focus({preventScroll:true});
        root.querySelector('[role=status]').textContent='Experiment reset.';
      } else refresh(key);
    };
    if(n===9) updateCapstoneStep=()=>refresh('step');
    refresh('init');
  }


  const questions=[
  {
    "id": "R01",
    "question": "When does the library close Saturday?",
    "label": "library",
    "answer": "Saturday library hours are 10 am to 4 pm."
  },
  {
    "id": "R02",
    "question": "Where is technology support?",
    "label": "technology",
    "answer": "Technology support is in Birch Hall 210."
  },
  {
    "id": "R03",
    "question": "How do I find academic advising?",
    "label": "advising",
    "answer": "Advising is in Cedar Hall 102."
  },
  {
    "id": "R04",
    "question": "What does CS205 require?",
    "label": "course",
    "answer": "CS205 requires CS101."
  },
  {
    "id": "R05",
    "question": "Can a group book a study room?",
    "label": "room",
    "answer": "Groups of two or more may request a study room for up to four hours."
  },
  {
    "id": "R06",
    "question": "What does parking cost?",
    "label": "parking",
    "answer": "Ask parking services for current rates."
  }
];
  const model={
  "model": "campus-nb",
  "purpose": "Fictional classroom directory. Classify a short question, then look up a prepared answer.",
  "algorithm": "Multinomial naive Bayes with add-one smoothing and lowercase word counts",
  "data_version": "campus-synthetic-1",
  "versions": {
    "v1": {},
    "v2": {
      "library": "Saturday library hours are 10 am to 8 pm."
    }
  },
  "examples": {
    "library": [
      "what are the library hours",
      "library closing time on saturday",
      "saturday library schedule"
    ],
    "technology": [
      "computer technology support",
      "where can I get technology help",
      "IT help desk office"
    ],
    "advising": [
      "find my academic advisor",
      "academic advising location",
      "where is advising"
    ],
    "course": [
      "cs205 course prerequisite",
      "cs205 requires which class",
      "prerequisite before cs205"
    ],
    "room": [
      "reserve a group room",
      "study room booking time",
      "study room group size"
    ],
    "parking": [
      "price of a parking permit",
      "student parking cost",
      "fees to park a car"
    ]
  }
};
  const historical={
  "question": "Which input should I investigate first?",
  "answer": "Your trace shows the condition rejected 70, yet the expected result is 1. What should the boundary score itself be treated as — included or excluded?",
  "label": "tutor",
  "model": "Qwen4-35B-A3B-128K",
  "provenance": "Prior SIU AI programming tutor classroom run, saved student turn and answer. Trace context was provided. The time and token total refer to that earlier call, not local replay.",
  "elapsed_ms": 799,
  "usage": {
    "total_tokens": 311,
    "completion_tokens": null
  }
};
  const id=(i,prefix='R')=>prefix+String(i+1).padStart(2,'0');
  const series=(length,fn)=>Array.from({length},(_,i)=>fn(i));
  const fmt=(x,places=2)=>Number(x.toFixed(places));
  const pct=(a,b)=>fmt(100*a/b,1)+'%';
  const ascending=values=>[...values].sort((a,b)=>a-b);
  function median(values) {
    const sorted=ascending(values), mid=Math.floor(sorted.length/2);
    return sorted.length%2?sorted[mid]:(sorted[mid-1]+sorted[mid])/2;
  }
  const tail=values=>ascending(values)[Math.ceil(values.length*.95)-1];
  const strip=(...parts)=>'<div class="sm-strip">'+parts.map(([label,value])=>panel(label,metric(value))).join('')+'</div>';
  const chip=(label,value,marked=false)=>'<div class="sm-chip'+(marked?' sm-marked':'')+'"><span>'+label+'</span>'+value+'</div>';
  const chips=items=>'<div class="sm-records">'+items.join('')+'</div>';
  const lookup=(topic,version)=>model.versions[version][topic]||questions.find(q=>q.label===topic)?.answer||'No matching answer.';
  const answer=(key,version)=>lookup(questions[key].label,version);
  const inspect=(size=5,start=0,prefix='R')=>select('inspect','Request',series(size,i=>id(i,prefix)))
    .replace('value="'+start+'"','value="'+start+'" selected');
  const next=()=>action('next','Next request');
  const advance=(event,key='inspect')=>{
    const menu=input(key);
    if(event==='next') menu.selectedIndex=(menu.selectedIndex+1)%menu.options.length;
    return menu.selectedIndex;
  };
  const report=(name,records)=>panel(name,note('This report is read-only. Select the text, then use Copy or press Ctrl+C (⌘C on Mac). Paste it into your notes before resetting or leaving.')+
    action('select-report','Select report text')+
    '<textarea readonly rows="10" aria-label="'+name+'">'+html(records.join('\n'))+'</textarea>');
  function stacked(parts,total){
    return '<div class="sm-bar" aria-hidden="true">'+parts.map(([cls,num])=>
      '<i class="'+cls+'" style="width:'+100*num/Math.max(total,.001)+'%"></i>').join('')+'</div>';
  }
  const legend=(first,second)=>'<div class="sm-legend"><span><i class="sm-swatch"></i>'+first+'</span><span><i class="sm-swatch"></i>'+second+'</span></div>';
  const track=(label,text,bars,chosen=false)=>'<div class="sm-track sm-rule'+(chosen?' sm-focus':'')+'"><div class="sm-line"><strong>'+label+
    (chosen?' · selected':'')+'</strong><span>'+text+'</span></div>'+bars+'</div>';
  function schedule(arrivals,ms,workers,waiting=Infinity) {
    const available=Array(workers).fill(0), records=[];
    for(const [i,arrival] of arrivals.entries()){
      const earliest=Math.min(...available), worker=available.indexOf(earliest);
      const queued=records.filter(r=>!r.rejected&&r.start>arrival).length;
      if(earliest>arrival&&queued>=waiting){
        records.push({i,arrival,rejected:true,queued});
        continue;
      }
      const start=Math.max(arrival,earliest), end=start+ms;
      records.push({i,arrival,worker:worker+1,start,end,work:ms,wait:start-arrival,total:end-arrival,queued});
      available[worker]=end;
    }
    return records;
  }
  function timeline(rows,selected,unit='s') {
    const scale=Math.max(...rows.filter(r=>!r.rejected).map(r=>r.end));
    const spaced=rows.some(r=>r.arrival>0);
    return panel('Request timeline · '+unit,legend('Queue','Inference')+
      note(spaced?'All bars share one clock. Blank space before a bar is time before arrival. Elapsed time starts when that request arrives.':
        'All requests arrive at 0 s. Add queue time and work to get the time to reply.')+
      rows.map(r=>track(id(r.i),r.rejected?'Refused · queue full':
        'Worker '+r.worker+' · '+r.wait+' + '+r.work+' = '+r.total+' '+unit+
        (spaced?' elapsed · arrived at '+r.arrival+' '+unit+' · finished at '+r.end+' '+unit:''),
        r.rejected?'':stacked([['blank',r.arrival],['queue',r.wait],['',r.work]],scale),selected===r.i)).join(''));
  }

  function trace(){
    const rows=schedule([0,0,0,0,0],2,1,4);
    let stage=0;
    mount('Where did ten seconds go?',
      inspect(5,4)+select('process','Process',['Running','Stopped'])+select('port','Client port',['8765','8766']),
      action('event','Next event',true)+action('full','Full trace'),event=>{
        const k=val('inspect'), job=rows[k], question=questions[k];
        const up=!val('process'), matched=!val('port');
        stage=!up||!matched?0:event==='full'?3:event==='event'?stage%3+1:0;
        const evidence=[
          id(k)+' · received at 0 s',
          id(k)+' · inference starts at '+job.start+' s',
          id(k)+' · response at '+job.end+' s · HTTP 200'
        ];
        const message=!up?result('Process stopped','No service is listening. Choose Running to start the local process.',true):
          !matched?result('Wrong port','The client tried 8766 but FastAPI listens on 8765. No inference ran.',true):
          result([id(k)+' · trace ready',...evidence][stage],[
            'Next event opens one record at a time. The timeline previews all five requests.',
            'The server accepted this request. Others that arrived at the same time may already be ahead of it.',
            'The worker picked up this question after '+job.wait+' s in the queue.',
            job.wait+' s waiting + 2 s working = '+job.total+' s overall. Next event replays the trace.'
          ][stage]);
        return message+
          flow(node('Client','done'),node('FastAPI · 8765',up&&matched&&stage>=1?'done':''),node('Model v1',stage>=2?'done':''),node('Reply',stage===3?'done':''))+
          grid(panel('Local request',block('POST http://127.0.0.1:'+choose('port')+'/predict\n'+stringify({id:id(k),question:question.question}))),
            panel('Trace · '+id(k),stage?list(evidence.slice(0,stage))+(stage===3?row('Reply',question.answer):note('Choose Next event to continue.')):note(up&&matched?'Choose Next event or Full trace.':'The service did not receive a request.')))+
          (up&&matched?timeline(rows,k)+note('Seed 42 · Student numbers break arrival ties. This clock ignores network and app overhead. The Python service logs all three events.'):'');
      });
  }

  // Same count-based topic classifier as inference.py. Timings are fixed classroom values.
  const words=text=>text.toLowerCase().match(/[a-z0-9]+/g)||[];
  function classify(text){
    const entries=Object.entries(model.examples);
    const vocab=new Set(words(entries.map(([,samples])=>samples.join(' ')).join(' ')));
    const known=words(text).filter(word=>vocab.has(word));
    const total=entries.reduce((n,[,examples])=>n+examples.length,0);
    if(!known.length)return 'unknown';
    const scored=entries.map(([topic,samples])=>{
      const bag=words(samples.join(' '));
      const score=known.reduce((sum,w)=>sum+Math.log((1+bag.filter(x=>x===w).length)/(bag.length+vocab.size)),Math.log(samples.length/total));
      return {topic,score};
    });
    return scored.sort((a,b)=>b.score-a.score)[0].topic;
  }
  function serving(){
    mount('What did the clock measure?',
      select('run','Run',['CPU · cold','CPU · warm','Saved SIU example','Token exercise'])+
      select('version','Model',['v1','v2'])+select('topic','CPU question',['Library','Technology','Advising','Course','Room','Parking'])+
      select('tokenCount','Output tokens',['40','80','120'])+select('generate','Generation time',['2 s','1 s','4 s'])+
      select('delay','Before output',['0.5 s','0 s','1 s']),'',()=>{
        const run=val('run');
        for(const key of ['version','topic','tokenCount','generate','delay']){
          const control=input(key);
          const hide=['version','topic'].includes(key)?run>1:run!==3;
          control.disabled=hide;
          control.parentElement.hidden=hide;
        }
        if(run===2)return result('Historical example · no new call','The earlier call used a tutor prompt with a trace. Its duration and token count describe that request alone.')+
          strip(['Elapsed',historical.elapsed_ms+' ms'],['Total tokens',historical.usage.total_tokens],['Output tokens','Unknown'])+
          panel('Saved SIU tutor reply',flow(node('Client'),node('SIU gateway'),node('Qwen4'))+row('Model',historical.model)+
            row('Question',historical.question)+row('Reply',historical.answer)+
            row('Correct?','Unknown. The saved example omits the trace needed to check this reply.')+
            note('A token is a piece of text. The total includes input and output. Without an output count you cannot calculate output tokens per second. This record cannot establish today’s speed.'));
        if(run===3){
          const tokens=Number(choose('tokenCount')),gen=parseFloat(choose('generate')), delay=parseFloat(choose('delay'));
          const total=gen+delay;
          return result('Separate simulation · '+tokens+' output tokens','A token is a piece of text. The browser and Python exercises use different invented examples. Neither measures the saved SIU reply.')+
            strip(['Before output',delay+' s'],['Generation',gen+' s'],['All elapsed',total+' s'])+
            panel('Two rates for one reply',legend('Startup','Generation')+stacked([['queue',delay],['',gen]],total)+
              row('While generating',tokens+' ÷ '+gen+' = '+fmt(tokens/gen)+' output tokens/s')+
              row('Including startup',tokens+' ÷ '+total+' = '+fmt(tokens/total)+' output tokens/s')+
              note('Compare rates only after choosing the same start and stop points.'));
        }
        const k=val('topic'), q=questions[k], version=choose('version'), topic=classify(q.question);
        const prediction=lookup(topic,version);
        const correct=topic===q.label&&prediction===q.answer;
        return result(correct?'Answer matches the reference':'Correct topic, wrong answer',
          correct?'The classifier picks a topic. The application uses it to select an answer from the directory.':'Compare the model versions. The label stays the same while the versioned answer table changes.',!correct)+
          panel('CPU classifier · '+choose('run'),legend('Load','Classify and look up')+
            [['Cold',120],['Warm',0]].map(([label,time],i)=>track(label,time+' + 20 = '+(time+20)+' ms',stacked([['queue',time],['',20]],140),run===i)).join('')+
            (run===1?'<details><summary>Check the warm rate</summary>'+p('At 20 ms per warm request, one worker could finish 1,000 ÷ 20 = 50 requests/s if nothing else took time.')+'</details>':''))+
          panel('Prediction · campus-nb '+version,row('Question',q.question)+row('Predicted topic',topic)+row('Returned text',prediction)+row('Reference',q.answer)+
            note('This browser runs the small word-count classifier locally. The timings are simulated. A real CPU run will vary.'));
      });
  }

  function packaging(){
    let builds=[],phase='Stopped';
    mount('Build inputs and service probes',
      select('deps','Dependencies',['Pinned','Floating'])+select('version','Model',['v1','v2'])+select('file','Model file',['Included','Missing file']),
      action('build','Build and start',true)+action('load','Finish loading')+action('rebuild','Clean rebuild')+
      action('clear','Start comparison')+action('stop','Stop'),event=>{
        if(event==='clear'){builds=[];phase='Stopped';}
        if(event==='stop')phase='Stopped';
        const mint=()=>{
          const changed=val('deps')&&builds.length;
          const pkg=changed?'release B':'release A';
          const version=choose('version'), file=!val('file');
          return {version,pkg,file,label:'campus-'+version+'-'+pkg.at(-1)+(file?'':'-incomplete')};
        };
        if(['build','rebuild'].includes(event)){
          builds.push(mint());
          phase='Loading';
        }
        // Floating can select a different package for the very next build.
        const plan=mint();
        const last=builds.at(-1), first=builds[0];
        if(event==='load'&&phase==='Loading'){
          phase=last.file?'Ready':'Missing model';
          last.probes='/health 200 · /ready '+(last.file?'200':'503');
        }
        const alive=phase!=='Stopped', ready=phase==='Ready';
        const readiness=ready?'200 · ready':!alive?'Offline':phase==='Missing model'?'503 · missing file':'503 · wait';
        const changed=first&&first.label!==last.label;
        const hint=event==='load'&&!alive?'Build and start first.':
          ({Stopped:'No process is listening. Build and start creates a local process.',
            Loading:'The process answers its health probe. Select Finish loading before rebuilding so you can compare both readiness checks.',
            Ready:'The model loaded. Check its answers separately before releasing.',
            'Missing model':'Waiting will not restore the file. Set Model file to Included, choose Clean rebuild, then Finish loading.'})[phase];
        const manifest=x=>x?row('Build label',code(x.label))+row('Dependency',x.pkg)+
          row('Model','campus-nb '+x.version+(x.file?'':' · missing'))+
          row('After loading',x.probes||(x===last&&phase==='Loading'?'Select Finish loading.':'No completed check.')):note('No build yet.');
        return result('Process · '+phase,hint,phase==='Missing model')+
          strip(['/health',alive?'200 · alive':'Offline'],['/ready',readiness],['Running model',ready?last.version:'None'])+
          grid(panel('First build',manifest(first)),panel('Latest build',manifest(last)))+
          (builds.length>1?panel('Build comparison',test(!changed,'Matching labels','Inputs changed')+
            note('These are teaching labels for the selected inputs. They do not prove two real images are byte-for-byte identical.')):'')+
          panel('Next build · manifest',block('Python 3.12.12 · FastAPI 0.168.1\ncampus-nb '+plan.version+' · '+choose('file')+'\nExample dependency · '+plan.pkg+'\nconfig.json · 127.0.0.1:8765\nPYTHONUNBUFFERED=1')+
            note('The example dependency is fictional. Pinned always selects A. Floating selects B after the first build. Start comparison clears the history and retains your settings. This simulates startup stages without running a container.'));
      });
  }

  function queue(){
    mount('Admit, wait or refuse?',
      select('workers','Workers',['1','2','3','4'])+select('capacity','Waiting places',['0','1','2','3','4']).replace('value="3"','value="3" selected')+
      select('arrival','Arrivals',['Five at once','Spaced arrivals'])+inspect(),next(),event=>{
        const i=advance(event),workers=Number(choose('workers')), capacity=Number(choose('capacity'));
        const rows=schedule(series(5,k=>val('arrival')?k*2:0),2,workers,capacity);
        const r=rows[i], accepted=rows.filter(item=>!item.rejected), elapsed=Math.max(...accepted.map(x=>x.end));
        const peak=Math.max(...rows.map(x=>x.queued+Number(!x.rejected&&x.wait>0)));
        return result(id(i)+' · '+(r.rejected?'HTTP 429 · refused':r.wait?'Waited '+r.wait+' s':'Started immediately'),
          r.rejected?'The worker slots and waiting places were full. A refused request has no completion time.':
          'Arrived at '+r.arrival+' s, started at '+r.start+' s and finished at '+r.end+' s. Time to reply was '+r.total+' s.',r.rejected)+
          strip(['Completed',accepted.length+'/5'],['Throughput',fmt(accepted.length/elapsed)+' req/s'],['Peak waiting',peak+' in line'],['Last finish',elapsed+' s'])+
          timeline(rows,i)+panel('Over this run',row('Seed','42 · five questions in ID order')+
            row('Throughput',accepted.length+' completed ÷ '+elapsed+' s of elapsed time')+
            note('One worker is one slot for active work. Waiting places exclude active work. Spaced arrivals are two seconds apart. A finishing worker frees its slot before a same-time arrival.'));
      });
  }
  // 4. Lookup is free on this clock. A miss occupies a whole worker batch.
  function batching(){
    const jobs=[0,1,2,3,0,1];
    const cache=new Map();
    let resultRows=[],version='v1',batches=0,elapsed=0,peak=0,initial=0,matching=0;
    function run(width,capacity,useVersion) {
      initial=cache.size;peak=initial;elapsed=0;batches=0;resultRows=[];
      matching=[...cache.values()].filter(item=>!useVersion||item.version===version).length;
      for(let i=0;i<jobs.length;i+=width) {
        const misses=[];
        for(let j=i;j<i+width;j++){
            const k=jobs[j],key=(useVersion?version+' · ':'')+questions[k].question;
          const stored=cache.get(key);
          const record={i:j,k,key,start:elapsed};
          resultRows.push(record);
          if(stored){
            cache.delete(key); cache.set(key,stored);
            Object.assign(record,stored,{hit:true,end:elapsed});
          } else misses.push(record);
        }
        if(misses.length){
          batches++;
          elapsed+=misses.length===1?2:3;
          for(const item of misses){
            const value={version,reply:answer(item.k,version)};
            Object.assign(item,value,{hit:false,batch:batches,end:elapsed});
            if(capacity){
              if(cache.size===capacity)cache.delete(cache.keys().next().value);
              cache.set(item.key,value);
              peak=Math.max(peak,cache.size);
            }
          }
        }
      }
    }
    mount('Batch work and reuse answers',
      select('batch','Batch policy',['Single','Pairs'])+
      select('cache','Cache capacity',['Off','2 entries','4 entries'])+
      select('key','Cache key',['Prompt only','Prompt + version'])+inspect(6),
      action('repeat','Repeat v1',true)+action('v2','Run v2')+next(),event=>{
        const size=val('cache')*2;
        if(!['inspect','next'].includes(event)){
          if(!['repeat','v2'].includes(event)) cache.clear();
          version=event==='v2'?'v2':'v1';
          run(val('batch')+1,size,val('key')===1);
        }
        const r=resultRows[advance(event)], hits=resultRows.filter(x=>x.hit).length;
        const stale=resultRows.filter(x=>x.version!==version).length;
        const wrong=resultRows.filter(x=>x.reply!==questions[x.k].answer).length;
        const library=resultRows[0];
        const tracks=resultRows.map(x=>track(id(x.i)+' · '+questions[x.k].label,
          (x.hit?'Hit '+x.version:'Batch '+x.batch)+' · reply at '+x.end+' s',
          stacked([['queue',x.start],['',x.end-x.start]],12),r.i===x.i)).join('');
        const start=!size?'Cache off.':matching?'Warm cache · '+matching+' saved keys match this run.':
          initial?'Cold for this version. The saved keys belong to another version.':'Cold cache · empty at the start.';
        return result(stale?'Stale cache · '+stale+' replies from a different version':'Run complete · '+version,start+' '+
          (stale?'Even identical wording counts as stale if another version wrote the reply.':
          version==='v2'?'Fresh v2 text can still be wrong. The approved v1 directory lists 4 pm.':
          size?'Repeat v1 reuses saved entries. Changing the policy starts over.':'Every request needs fresh work.'),!!stale)+
          strip(['Batches run',batches],['Worker time',elapsed+' s'],['p95 · n=6',tail(resultRows.map(x=>x.end))+' s'],
            ['Hit rate',pct(hits,6)],['Cache hits',hits+'/6'],['Peak entries',size?peak+' of '+size:'0 · off'])+
          panel('Library comparison · '+version,row('Returned · '+library.version,library.reply)+row('Fresh · '+version,answer(0,version))+
            row('Across all six','Stale '+stale+' · Wrong '+wrong)+
            note(version==='v2'?'Stale counts replies from another version. Wrong counts replies that differ from the directory, where the library closes at 4 pm. Save both replies and versions before Reset.':'The cache keeps the most recently used entries.'))+
          panel('Six requests at time zero',legend('Wait in line','Worker time')+tracks+
            note('Full width is 12 s. One miss takes 2 s. Two misses in a pair take 3 s together. A hit needs no extra work here, but waits behind earlier batches.'))+
          panel('Inspect '+id(r.i),row('Question',questions[r.k].question)+row('Key',code(r.key))+row('Answer · '+r.version,r.reply)+
            row('Time to reply',r.start+' s in line + '+(r.end-r.start)+' s work = '+r.end+' s total'))+
          panel('Cache now · oldest first',cache.size?list([...cache.entries()].map(([key,value])=>code(key)+' · '+value.version)):note('Caching is off.'));
      });
  }

  const times=[10,20,20,30,40,50,60,70,80,100,110,120,130,140,150,160,170,180,200,900];
  function dashboard(){
    mount('What did the dashboard hide?',
      select('window','Window',['All 20','First 10','Last 10'])+inspect(20,19,'L'),next(),event=>{
        const begin=val('window')===2?10:0, end=val('window')===1?10:20;
        const values=times.slice(begin,end), count=values.length;
        const menu=input('inspect');
        for(const [i,opt] of [...menu.options].entries())opt.disabled=i<begin||i>=end;
        if(menu.selectedOptions[0].disabled)menu.selectedIndex=end-1;
        if(event==='next'){
          do{menu.selectedIndex=(menu.selectedIndex+1)%20;}while(menu.selectedOptions[0].disabled);
        }
        const selected=val('inspect');
        const sorted=ascending(values), mid=count/2, rank=Math.ceil(count*.95);
        const total=times[selected], wait=selected===19?800:Math.floor(total*.2), work=total-wait;
        const log={id:id(selected,'L'),version:'v1',status:'ok',queue_ms:wait,inference_ms:work,total_ms:total};
        const buckets=[25,50,100,200,250,500,1000].map(limit=>{
          const below=values.filter(x=>x<=limit).length;
          return track('≤ '+limit+' ms',below+'/'+count,bar(below/count));
        }).join('');
        return result(log.id+' · '+total+' ms',wait+' ms waiting + '+work+' ms running. '+(wait>work?'Investigate the queue first.':'Here the work itself takes longer than the queue.'))+
          strip(['Requests',count],['Median',median(values)+' ms'],['p95',tail(values)+' ms'],['Maximum',Math.max(...values)+' ms'])+
          grid(panel('Structured log',block(stringify(log))),panel('Trace · '+log.id,
            legend('Queue','Inference')+stacked([['queue',wait],['',work]],total)+row('Arrived','0 ms')+row('Started',wait+' ms')+row('Sent',total+' ms')+
            note('This trace uses its own clock starting at arrival. The split between waiting and work is invented for tracing.')))+
          panel('Ordered times · ms',chips(sorted.map((x,i)=>chip('Rank '+(i+1),x+' ms')))+
            note('Write down the two middle times and the p95 rank. Open the calculation to check your work.')+
            '<details><summary>Show calculation</summary>'+
            row('Median','Ranks '+mid+' and '+(mid+1)+' give ('+sorted[mid-1]+' + '+sorted[mid]+') ÷ 2 = '+median(values)+' ms.')+
            row('p95','Round 0.95 × '+count+' up to rank '+rank+'. Read '+sorted[rank-1]+' ms there.')+'</details>'+
            note('Changing Request only changes the trace. Change Window to recalculate the dashboard.'))+
          panel('Duration histogram · cumulative',note('Each bar counts every request at or below that limit. Only the browser uses a 200 ms boundary. The Python metrics use seconds and include 0.25 s (250 ms) instead.')+buckets);
      });
  }

  function failures(){
    mount('A bounded retry experiment',
      select('fault','Condition',['One outage','Healthy','Slow inference','Dependency down','Malformed input'])+
      select('timeout','Timeout per attempt',['120 ms','600 ms'])+select('retries','Retries',['1','0'])+
      toggle('fallback','Show fallback')+toggle('dup','Duplicate delivery',false)+toggle('protect','Protect duplicates'),
      '',()=>{
        const fault=val('fault'),limit=val('timeout')?600:120,retries=Number(choose('retries'));
        const events=[],outcomes=[];
        let ms=0,saved=false,replies=0,attempts=0,recovered=0,failed=0,duplicate=0,firstUnavailable=fault===0;
        const deliveries=on('dup')?2:1;
        function add(step,status,delay) {
          events.push({step,status,start:ms,delay});ms+=delay;
        }
        for(let d=1;d<=deliveries;d++){
          if(on('protect')&&saved){
            outcomes[d-1]=200;
            add('Delivery '+d,'200 · previous reply reused',1);duplicate++;continue;
          }
          let success=false;
          for(let a=0;a<=retries;a++){
            attempts++;
            const status=fault===4?422:fault===3||firstUnavailable?503:fault===2&&limit<535?504:200;
            firstUnavailable=false;
            outcomes[d-1]=status;
            const duration=status===422?1:status===503?5:status===504?limit:fault===2?535:35;
            const messages={422:'invalid question',503:'unavailable',504:'timeout',200:'answer returned'};
            add('Delivery '+d+' · attempt '+(a+1),status+' · '+messages[status],duration);
            if(status===200){success=true;saved=true;replies++;if(a>0)recovered++;break;}
            if(status===422||a===retries)break;
            add('Backoff','Wait before retry',50);
          }
          if(!success)failed++;
        }
        const rows=events.map(e=>track(e.step,e.status+' · '+e.delay+' ms',stacked([['blank',e.start],[e.step==='Backoff'?'queue':'',e.delay]],ms))).join('');
        const mixed=failed>0&&failed<deliveries;
        const message=status=>status===200?'The library closes at 4 pm on Saturday.':
          !on('fallback')?'No fallback text was supplied.':status===422?'Choose a supported question.':'The service is unavailable. Try again later.';
        const summary=mixed?result('Results by delivery',
          outcomes.map((status,i)=>'Delivery '+(i+1)+(status===200?' succeeded with ':' failed with ')+status+'.').join(' ')+
          ' One reply was saved. No retry ran. '+(on('fallback')?'Only the failed delivery showed a fallback.':'No fallback text was supplied.'),true):
          result(failed?(failed>1?'Both deliveries failed':'Request failed'):duplicate?'Duplicate handled':replies>1?'Duplicate result recorded':recovered?'Recovered after a retry':'Answer returned',
          failed?(on('fallback')?'Fallback shown · ':'')+message(outcomes[0])+
          ' A fallback never counts as a successful answer.':duplicate?'The same ID reused the saved answer. Only one new reply was recorded.':
          replies>1?'Two identical deliveries produced two new replies. Turn on Protect duplicates.':message(200)+' The service saved this answer for this request ID.',
          !!failed||replies>1);
        return summary+
          strip(['Deliveries',deliveries],['HTTP calls',attempts+duplicate],['Replies saved',replies],['Recovered',recovered],['Failed',failed],['Elapsed',ms+' ms'])+
          (deliveries===2?panel('Final messages by delivery',outcomes.map((status,i)=>row('Delivery '+(i+1),message(status))).join('')):'')+
          panel('Timeline · same ID '+['F02','F01','F04','F03','F05'][fault],legend('Backoff','HTTP call')+rows+
            note('A retry is another attempt within one delivery. A duplicate is a new delivery of the same ID. Reusing a saved reply takes one HTTP call.'))+
          panel('Fault rules',row('Healthy','35 ms work on this illustrative clock. Slow inference adds 500 ms. The Python fault exercise measures real local work and adds only the delay.')+
            row('Unavailable','503 in 5 ms. One outage affects only the first attempt.')+
            row('Timeout','504 at the selected limit. One retry waits 50 ms first.')+
            row('Malformed input','422 in 1 ms. Retrying the same invalid input cannot fix it.')+
            note('Recovered and failed count deliveries. Protect duplicates remembers only successful replies.'));
      });
  }
  // Python Random(seed).shuffle applied to four copies of the first five sample IDs.
  const orders={
    42:[5,1,5,5,5,4,1,4,2,3,3,1,2,2,3,2,3,4,1,4],
    77:[2,4,5,1,1,1,3,3,4,5,5,2,5,2,4,3,3,2,1,4]
  };
  function summarize(rows,queueLimit=50) {
    const correct=rows.filter(r=>r.correct).length, failures=rows.filter(r=>r.failed).length;
    const n=rows.length;
    const p95=tail(rows.map(r=>r.total)), queue95=tail(rows.map(r=>r.wait));
    const flags=[];
    if(correct/n<.95)flags.push('quality');
    if(failures/n>.05)flags.push('errors');
    if(p95>250)flags.push('latency');
    if(queue95>queueLimit)flags.push('queue');
    return {rows,n,correct,failures,p95,queue95,flags,quality:pct(correct,n),errors:pct(failures,n)};
  }
  // The trial replays a small fixed set. Classify each distinct question with
  // the same model as Scenario 1, then look up its answer in the selected release.
  const predictedTopics=n>=7?questions.map(q=>classify(q.question)):[];
  function trial(seed,version,rush=false,workers=2,fault='answer',queueLimit=50) {
    const duration=fault==='slow'?320:35;
    const rows=orders[seed].map((caseNumber,i)=>{
      const k=caseNumber-1;
      const failed=fault==='errors'&&[1,11].includes(i);
      const wait=rush?Math.floor((i%5)/workers)*duration:0;
      const topic=failed?null:predictedTopics[k];
      const reply=failed?'HTTP 503':lookup(topic,fault==='answer'?version:'v1');
      const correct=!failed&&topic===questions[k].label&&reply===questions[k].answer;
      return {i,k,failed,wait,total:wait+duration,topic,reply,correct};
    });
    return {...summarize(rows,queueLimit),seed,version,rush,workers};
  }
  function score(title,t,showLoad=false) {
    const load=(t.rush?'Five at once':'One at a time')+' · '+t.workers+(t.workers===1?' worker':' workers');
    return panel(title,(showLoad?note(load):'')+metric(t.quality+' correct')+bar(t.correct/t.n)+
      row('Score',t.correct+'/'+t.n+' correct')+row('Total p95',t.p95+' ms')+
      row('Queue p95',t.queue95+' ms')+row('HTTP errors',t.errors+' · '+t.failures+'/'+t.n));
  }
  function receipt(t){
    return t.version+' · '+(t.rush?'groups of five':'one at a time')+' · '+t.workers+' workers · '+t.correct+'/'+t.n+
      ' correct ('+t.quality+') · errors '+t.errors+' · total p95 '+t.p95+' ms · queue p95 '+t.queue95+' ms';
  }
  const seedMenu=()=>select('seed','Workload seed',['42','77']);
  const browse=()=>inspect(20,1,'L');
  function sample(t,event,canary=false){
    const i=advance(event),r=t.rows[i];
    const name='Request '+id(i,'L')+' · '+t.version;
    const scope=canary?row(name,i<5?'Included in the canary and the full test.':'Outside the canary. Count this result only in the full test.')+
      note('Only L01 through L05 count toward the canary score. The Request menu lets you inspect all 20 candidate results.'):
      n===7&&t.version==='v2'?note('This reply comes from the full candidate test. Practice traffic above shows which version students would reach.'):
      n===9?row('Trace workload',(t.rush?'Five at once':'One at a time')+' · '+t.workers+' workers'):'';
    return panel(canary?'Full v2 test · all 20 requests':name,scope+
      row('Question '+id(r.k),questions[r.k].question)+
      (n===9?row('Predicted topic',r.topic)+row('Answer directory',t.version):'')+
      row('Expected',questions[r.k].answer)+row('Actual',r.reply)+
      row('Decision',test(r.correct,'Match',r.failed?'Service error':'Wrong answer'))+
      row('Time',r.wait+' ms queue + '+(r.total-r.wait)+' ms service = '+r.total+' ms')+
      note('Seed '+t.seed+' · L numbers identify requests. R numbers identify the five questions repeated four times each.')+
      '<details><summary>Inspect all 20 request IDs</summary>'+
      chips(t.rows.map(x=>chip(id(x.i,'L')+' · '+id(x.k),x.correct?'Match':x.failed?'Error':'Wrong',!x.correct)))+'</details>');
  }
  const failedIDs=t=>t.rows.filter(r=>!r.correct).map(r=>id(r.i,'L')).join(', ')||'None';
  // Follow a single request across releases even when the student inspects another row.
  function traceLines(phase,t,index) {
    const r=t.rows[index], q=questions[r.k];
    return [
      phase+' · '+t.version+' · '+id(r.i,'L')+' · '+q.id+' · '+q.question,
      ...(n===9?['Predicted topic · '+r.topic,'Answer directory · '+t.version]:[]),
      'Expected · '+q.answer,
      'Actual · '+r.reply,
      'Time · '+r.wait+' ms queue + '+(r.total-r.wait)+' ms service = '+r.total+' ms',
      'Alarms · '+(t.flags.join(' + ')||'None')
    ];
  }
  const gates=t=>[
    ['Sample · 20',t.n===20,t.n],['Accuracy ≥ 95%',t.correct/t.n>=.95,t.quality],
    ['Total p95 ≤ 250 ms',t.p95<=250,t.p95+' ms'],['HTTP errors ≤ 5%',t.failures/t.n<=.05,t.errors]
  ];
  const gateList=t=>chips(gates(t).map(([label,ok,value])=>chip(label,value+' · '+(ok?'pass':'fail'),!ok)));

  function releases(){
    let phase='Preview',canarySeen=false;
    mount('Should this release advance?',
      select('fault','Candidate fault',['Wrong hours','Slow only','Two errors','No fault'])+browse(),
      action('checks','Run checks',true)+action('canary','Canary')+action('promote','Promote')+
      action('rollback','Roll back')+action('verify','Verify baseline')+next(),event=>{
        const full=trial(42,'v2',false,2,['answer','slow','errors','none'][val('fault')]);
        const base=trial(42,'v1'), first=summarize(full.rows.slice(0,5));
        const ok=gates(full).every(([,pass])=>pass);
        const decision=ok?'All four checks passed. Start a Canary to test the first five requests.':
          'Promotion blocked. '+(full.correct<19?'v2 answered '+full.correct+' of 20 correctly. It needs at least 19. ':'')+
          'See Promotion checks for each failed rule. You can still try Canary with isolated requests.';
        const status={
          Preview:'Compare the 20-question preview. Choose Run checks to test the build.',
          Checked:'Evaluation complete. v1 serves 100% of practice traffic. '+decision,
          Canary:'Five of the twenty isolated test requests now go to v2. Save the score and traffic split before Roll back. The full evaluation decides promotion.',
          Promoted:'All four checks passed. The practice service now uses v2 for all requests.',
          Restored:'All traffic is back on v1. Select Verify baseline to run the same 20 questions again.',
          Verified:'The v1 replay meets every limit and reproduces the original answers. Save your results before Reset.'
        };
        let warning='';
        if(event==='fault'||event==='checks'){
          phase=event==='fault'?'Preview':'Checked';
          canarySeen=false;
        }
        if(event==='canary'){
          if(phase==='Checked'||phase==='Canary'){phase='Canary';canarySeen=true;}
          else warning='Choose Run checks before starting a canary.';
        }
        if(event==='promote'){
          if(phase!=='Canary')warning='Run checks and start a canary first.';
          else if(!ok)warning='Failed checks · '+full.flags.join(', ')+'. Roll back before verifying v1.';
          else phase='Promoted';
        }
        const noTrial='No practice traffic has reached v2 yet. Select Run checks, then Canary. Try Promote before you roll back.';
        if(event==='rollback'){
          if(phase==='Canary'||phase==='Promoted')phase='Restored';
          else warning=canarySeen?'Traffic already returned to v1. Select Verify baseline.':noTrial;
        }
        if(event==='verify'){
          if(['Restored','Verified'].includes(phase)){
            const replay=trial(42,'v1');
            if(replay.rows.every((r,i)=>r.reply===base.rows[i].reply)&&!replay.flags.length)phase='Verified';
            else warning='Restored answers differ from baseline.';
          } else warning=canarySeen?'Roll back to v1 before running verification.':noTrial;
        }
        const restored=['Restored','Verified'].includes(phase);
        const live=phase==='Canary'?'v1 75% · v2 25%':phase==='Promoted'?'v2 100%':'v1 100%';
        const evaluation=phase==='Preview'?node('Evaluate'):ok?node('Evaluate · pass','done'):node('Evaluate · hold','hold');
        return result(warning?'Action blocked':phase+' · '+live+' of practice traffic',warning||status[phase],
            !!warning||(!ok&&(phase==='Checked'||phase==='Canary')))+
          panel('Practice traffic · '+live,flow(node('Build',phase==='Preview'?'':'done'),node('Ready',phase==='Preview'?'':'done'),evaluation,node('Canary',phase==='Canary'?'current':phase==='Promoted'?'done':''))+
            note('Run checks or changing the fault starts a fresh v1 trial. Only Wrong hours represents the supplied v2 defect. The other choices isolate different failure types.'))+
          grid(score('Baseline · v1',base),score('Candidate · v2',full))+
          panel('Promotion checks · v2',gateList(full)+row('Failed requests',failedIDs(full))+
            note('These IDs identify wrong answers and HTTP errors. A slow but correct answer still counts toward total p95. The first five requests alone cannot satisfy the sample requirement.'))+
          (canarySeen?panel(phase==='Canary'?'Canary · first five':'Earlier canary · first five',
            row('Traffic during canary','v1 75% · v2 25%')+row('Correct',first.correct+'/5 · '+first.quality)+
            row('Failed requests',failedIDs(first))+row('p95',first.p95+' ms')):'')+
          (phase==='Verified'?panel('Verified · v1',gateList(base)):'')+
          sample(restored?base:full,event,phase==='Canary');
      });
  }

  function incident(){
    let version='v2';
    mount('Separate demand from a bad release',
      select('traffic','Traffic',['Five at once','Normal traffic'])+
      select('workers','Workers',['2','4','1','3'])+
      select('threshold','Queue threshold',['50 ms','100 ms'])+seedMenu()+browse(),
      action('rollback','Roll back',true)+action('inject','Restore fault')+next(),event=>{
        if(event==='rollback')version='v1';
        if(event==='inject')version='v2';
        const queueLimit=val('threshold')?100:50, burst=!val('traffic');
        const seed=choose('seed'), workers=Number(choose('workers'));
        const start=trial(seed,'v2',true), normal=trial(seed,'v1');
        const current=trial(seed,version,burst,workers,'answer',queueLimit);
        const overloaded=current.queue95>50, quality=current.flags.includes('quality');
        const warning=!!current.flags.length, label=warning?'Alert · '+current.flags.join(' + '):'No active alarms';
        const resolution=overloaded&&current.queue95<=queueLimit?
          'Queue still exceeds the original 50 ms target. The '+current.queue95+' ms queue p95 passes the active '+queueLimit+' ms alert rule. Changing a rule does not shorten the wait.':
          overloaded?'Queue p95 exceeds the original 50 ms target.':quality&&!burst?'One request at a time meets the queue target. Replay Five at once to test capacity under a rush. The wrong answers remain.':
          quality?'The burst meets the queue target. The release still gives wrong answers.':
          burst?'The original burst now passes the quality and queue checks.':'Replay Five at once to verify capacity under the incident workload.';
        const first=current.rows.slice(0,5);
        const before=start.rows.findIndex(r=>!r.correct);
        if(event==='seed')input('inspect').selectedIndex=before;
        return result(label+' · '+version,resolution,warning||overloaded)+
          grid(score('Healthy reference · v1',normal,true),score('Running · '+version,current,true))+
          panel('Alert rules · 20 requests',row('Active alert rule','Queue p95 '+current.queue95+' ms '+(current.queue95>queueLimit?'exceeds ':'is within ')+queueLimit+' ms')+
            row('Original target','Queue p95 ≤ 50 ms · '+test(!overloaded,'met','missed'))+
            row('Quality',current.quality+' correct · 95% required')+
            row('Failed IDs',failedIDs(current))+note('Failed IDs count wrong replies. A queue alarm can remain even when all answers match.'))+
          panel('First five traces · time from arrival',legend('Queue','Inference')+first.map(x=>track(id(x.i,'L'),
            x.wait+' + 35 = '+x.total+' ms',stacked([['queue',x.wait],['',35]],175))).join(''))+
          sample(current,event)+
          panel('Response checklist',list(['Record the seed, release and arrival pattern. Here the window is one trial of 20 requests. In a real incident, also record the start and end times.','Compare the same questions on v1 and v2.','Repeat with the same arrival pattern and more workers.','Verify both alarms against their original limits.']))+
          report('Incident report',['Browser simulation · seed '+seed,'Initial incident · '+receipt(start),
            'Initial failed IDs · '+failedIDs(start),...traceLines('First failure',start,before),
            'Current · '+receipt(current),...traceLines('Same request now',current,before),
            'Active alert rule · queue p95 above '+queueLimit+' ms or accuracy below 95% (20 requests).',
            'Original target · queue p95 ≤ 50 ms · '+(overloaded?'missed':'met'),label,
            'Failures after the change · '+failedIDs(current)+' (wrong replies)',resolution]);
      });
  }

  // The guide moves the same simulator between articles. Refresh the advice, never the trial.
  const capstonePage=()=>Number(root.closest('article[data-page]')?.dataset.page)||0;
  let updateCapstoneStep;
  if(n===9){
    let page=capstonePage();
    addEventListener('hashchange',()=>{
      if(page===capstonePage())return;
      page=capstonePage();
      updateCapstoneStep();
    });
  }
  function capstone(){
    const stages=['Stopped','Ready','Baseline','Incident','Rolled back','Capacity added','Verified','Shutdown'];
    let stage=0,rows=[],comparison=null,errors=[],verified=false;
    mount('Operate the campus service',seedMenu()+browse(),
      action('start','Start service',true)+action('baseline','Run baseline')+action('failure','Introduce fault')+
      action('rollback','Roll back')+action('capacity','Add capacity')+action('verify','Verify recovery')+
      action('stop','Stop service')+next(),event=>{
        const seed=choose('seed');
        const page=capstonePage();
        let problem='';
        const record=(name,version,rush,workers)=>rows.push({name,t:trial(seed,version,rush,workers)});
        const allowed={start:[0],baseline:[1],failure:[2],rollback:[3],capacity:[4],verify:[4,5],stop:[1,2,3,4,5,6]};
        if(allowed[event]&&!allowed[event].includes(stage)){
          problem=stage?'The current stage is '+stages[stage]+'. ':'No trial is running. ';
        }else if(event==='start')stage=1;
        else if(event==='baseline'){stage=2;record('Baseline','v1',false,2);}
        else if(event==='failure'){
          stage=3;
          comparison=trial(seed,'v2',false,2);
          record('Incident','v2',true,2);
          input('inspect').selectedIndex=comparison.rows.findIndex(r=>!r.correct);
        }else if(event==='rollback'){stage=4;record('Rollback','v1',true,2);}
        else if(event==='capacity'){
          if(!errors.length){
            problem='First select Verify recovery with two workers in Step 5. ';
          }else{
            stage=5;
            record('More capacity','v1',true,4);
          }
        }else if(event==='verify'){
          const retest=trial(seed,'v1',true,stage===4?2:4);
          const sameAnswers=retest.rows.every((r,i)=>r.k===rows[0].t.rows[i].k&&r.reply===rows[0].t.rows[i].reply);
          if(!retest.flags.length&&sameAnswers&&retest.n===20)stage=6;
          else {
            const warning='Queue p95 is '+retest.queue95+' ms. The original limit is 50 ms.';
            if(!errors.includes(warning))errors.push(warning);
            problem=warning+' ';
          }
        }else if(event==='stop')stage=7;
        if(stage===6)verified=true;
        const nextStep=[1,2,3,4,5,5,6,7][stage];
        const pause=page && (page<nextStep || (page===7 && (stage>=2 || (!stage && seed!=='77'))));
        const nextKey=pause?null:['start','baseline','failure','rollback',errors.length?'capacity':'verify','verify','stop',null][stage];
        // Stop at each lesson boundary, including when returning with a run already in progress.
        let guidance=[
          'Choose the seed for this run, then select Start service.',
          'Both probes passed. Select Run baseline once.',
          'Check your baseline figures. Select Introduce fault once.',
          'Save the first failed ID, topic, directory, replies and times. Then select Roll back.',
          errors.length?'Save Early check from the report. Select Add capacity.':'Check the repaired reply. Select Verify recovery with two workers.',
          'The service has four workers. Select Verify recovery again.',
          'Review Four stages, then select Stop service once.',
          verified?'Both probes are offline. Save the complete Rehearsal report for seed '+seed+'. Continue to Step 7.':
            'Shutdown came before verification. Save the partial report. Open Step 2, select Reset, choose seed '+seed+' and repeat Steps 2–6.'
        ][stage];
        if(page===7 && stage===0 && seed==='42'){
          guidance='If you saved both reports, go to the Capstone brief. For the second run, set Workload seed to 77. If the first report is missing, use the instructions above.';
        }else if(page===7 && stage===0){
          guidance='Seed 77 is selected. Select Start service for the second run.';
        }else if(page===7 && stage===1){
          guidance='Both probes passed. Select Run baseline, then open Step 3 without resetting.';
        }else if(page===7 && stage<7){
          guidance='Keep this run. Open Step '+nextStep+' in the step list to continue. On a small screen, open Show steps first.';
        }else if(page===7 && verified){
          guidance='Keep the report for seed '+seed+'. If you saved both reports, go to the Capstone brief. Otherwise follow the instructions above for the missing seed.';
        }else if(verified && stage===7 && page && page<6){
          guidance='Shutdown is complete. The report still contains the earlier results. Open Step 6 to save it without restarting.';
        }else if(page && page<nextStep && stage<7){
          guidance=[
            '',
            'Record the model and both probes. Continue to Step 2 for the baseline.',
            'Save the Baseline row from the Rehearsal report. Continue to Step 3 with this run.',
            'Record both alarms and the first failed ID. Open Step 4 before rolling back.',
            'Compare Before rollback and After rollback in the report. Open Step 5 for the recovery checks.',
            'Capacity is already added. Open Step 5 for the final check.',
            'Record the final result and both p95 times. Keep the service running for Step 6.'
          ][stage];
          if(page<nextStep-1 || (stage===4 && errors.length)){
            guidance='This run is ahead of the lesson. Use the Rehearsal report for earlier results. Continue at Step '+nextStep+' without resetting.';
          }
        }else if(!stage && page>=3){
          guidance='Use “Opened this step with the service offline?” above to restore the trial. Choose the seed for this run before starting.';
        }
        if(event==='capacity' && stage===4 && !errors.length)guidance='Save the result under Early check before adding capacity.';
        for(const button of root.querySelectorAll('.sm-actions button'))button.classList.toggle('primary',button.dataset.do===nextKey);
        input('seed').disabled=stage!==0;
        const current=rows.at(-1)?.t, alive=stage>0&&stage<7;
        const flags=current?.flags||[],version=alive?(current?.version||'v1'):'Offline';
        const firstFailure=comparison?.rows.findIndex(r=>!r.correct);
        const verification=verified?'Yes':stage===7?'Incomplete':stage===5?'Final check pending':
          errors.length?'Early check failed · queue delay':stage===4?'Early check pending':'Not tested yet';
        const evidence=['SIU Campus Inference Service · browser simulation','Seed '+seed+' · 20 cases per trial · work 35 ms per request',
          ...(stage?['Startup · v1 · /health 200 · /ready 200 · 2 workers']:[]),
          'Controls · quality ≥95%, errors ≤5%, total p95 ≤250 ms, queue p95 ≤50 ms',
          ...rows.map(r=>r.name+' · '+receipt(r.t)),...(comparison?['Matched v2 control · '+receipt(comparison),'Failed IDs · '+failedIDs(comparison)]:[]),
          ...(comparison?traceLines('Before rollback',rows[1].t,firstFailure):[]),
          ...(rows.length>=3?traceLines('After rollback',rows[2].t,firstFailure):[]),
          ...errors.map(e=>'Early check · '+e),
          ...(verified?['Final check · v1 · /health 200 · /ready 200 · all 20 answers match the baseline']:[]),
          'Recovery verified · '+verification.toLowerCase(),
          ...(stage===7?['Shutdown checks · /health Offline · /ready Offline']:[]),
          'Process · '+stages[stage]];
        const saved=report('Rehearsal report',evidence);
        const details=rows.map(r=>entry(row(r.name,receipt(r.t)))).join('');
        const incomplete=stage===7&&!verified;
        const reminder=incomplete?'Recovery was not verified. Keep the incident open. ':'';
        return result(problem?'Check the next action':stages[stage]+' · '+version,
            problem+reminder+guidance,!!problem||!!flags.length&&alive||incomplete)+
          strip(['Running model',version],['/health',alive?'200':'Offline'],['/ready',alive?'200':'Offline'],['Workers',alive?(current?.workers||2):0])+
          (stage===7?saved:'')+
          (current?panel('Last trial · '+rows.at(-1).name,row('Alarms',flags.join(' + ')||'None')+
            row('Quality',current.quality+' · '+current.correct+'/20 correct')+row('Queue p95',current.queue95+' ms')+
            row('Total p95',current.p95+' ms')+row('Errors',current.errors)+row('Verified recovery',verification)):'')+
          (comparison?panel('Same workload · one at a time',row('v1',receipt(rows[0].t))+row('v2',receipt(comparison))+
            row('Failed IDs',failedIDs(comparison))+note('These runs differ only in model version. The incident also changes the arrival pattern.')):'')+
          (rows.length?panel('Four stages · simulated',details)+sample(current,event):note('The first run creates the baseline. All workload traffic in this exercise stays in this page.'))+
          (stage===7?'':saved);
      });
  }
  const demos=[trace,serving,packaging,queue,batching,dashboard,failures,releases,incident,capstone];
  demos[n]();
})();
