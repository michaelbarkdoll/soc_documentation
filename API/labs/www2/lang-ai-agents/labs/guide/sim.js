/* Offline teaching models. Inputs are fixed fictional examples. No client, model or network is invoked. */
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
  const toggle = (key, name) => '<label class="sm-toggle"><input type="checkbox" data-key="'+key+'" checked>'+name+'</label>';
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
  const check = ok => test(ok,'Pass','Fail');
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
    'A client sends the question and reads the reply. Try the same question through LangChain and through the direct API.',
    'The latest message stays the same. Try a different conversation or a broken reply. A JSON object looks like a Python dictionary with double quotes around its keys.',
    'A tool is a Python function the assistant can ask to use. Try a different function or a broken input before the call runs.',
    'R1 is the room guide. R2 lists library hours. Change how much text the search returns and see what you can prove.',
    'A node is one step in the program. Next node runs one step. Finish run takes the remaining steps. Changing a menu starts over.',
    'Each thread is a separate conversation. Preparing a request saves a draft on the selected thread. Approval sends one simulated inquiry.',
    'A trace records one request from start to finish. Use Inspect span to read one step. A token is a small piece of text processed by the model.',
    'Current is the original assistant. Compare it with a proposed update or its repair on the same questions.',
    'The supervisor divides a question into jobs. One handoff sends a job to one specialist. Finish run continues until the team stops.',
    'Choose a case and press Run case. Review a waiting draft before starting another case. Copy your report before resetting.'
  ];
  function result(title, detail, warning=false) {
    return '<div class="sm-result'+(warning?' sm-warn':'')+'">'+heading(title)+p(detail)+'</div>';
  }
  function mount(title, fields, buttons, update) {
    root.setAttribute('aria-labelledby','sim-heading');
    root.innerHTML='<div class="sim-head"><div><p class="sim-tag">Offline simulation</p><h2 id="sim-heading">'+title+'</h2></div>'+
      action('reset','Reset')+'</div>'+p(introductions[n])+
      note('Fictional data. No model or network calls. '+(buttons?'':'Changes update the result immediately. ')+
        'Your work carries over between steps in this tab. Reset or reloading clears it. Save your notes before leaving.')+
      '<div class="sm-controls">'+fields+'</div>'+(buttons?'<div class="sm-actions">'+buttons+'</div>':'')+
      '<p class="sm-sr" role="status" aria-atomic="true"></p><div class="sm-output"></div>';
    // Do not restore old dropdowns over a new, empty simulation on Back.
    root.querySelectorAll('input,select,textarea').forEach(field=>field.setAttribute('autocomplete','off'));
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
      if (key==='reset') {
        demos[n]();
        root.querySelector('[data-do=reset]').focus({preventScroll:true});
        root.querySelector('[role=status]').textContent='Experiment reset.';
      } else refresh(key);
    };
    refresh('init');
  }

  // 0. The two clients package the same chat messages differently.
  function clients() {
    const recent=[];
    mount('Inside a gateway request',
      select('question','Question',['Where is advising?','What does parking cost?'],true)+
      select('client','Client',['LangChain','Direct API'])+
      select('access','Access',['Simulated key','Missing key'])+
      toggle('ground','Use only supplied facts'),'',()=>{
        const direct=val('client'), blocked=val('access'), unsupported=val('question'), risky=unsupported&&!on('ground');
        const system='Advising is in Cedar Hall 102.'+(on('ground')?' Use only supplied facts. Say when you do not know.':'');
        const answer=unsupported ? (risky?'Parking costs $5.':'I have no parking information.') : 'Advising is in Cedar Hall 102.';
        const path=direct?'response.choices[0].message.content':'response.content';
        const payload=direct ? {choices:[{message:{role:'assistant',content:answer}}]} : {type:'ai',content:answer};
        const outcome=blocked?'401 · No reply':answer+' '+code(path);
        recent.unshift(choose('client')+' · '+choose('question')+' → '+outcome);
        recent.length=Math.min(recent.length,2);
        return grid(
          panel('Messages in order',row('Directory entry','Advising · Cedar Hall 102 [A1]')+row('System',system)+row('User',choose('question'))+
            note('System gives the assistant its directions. User is the student’s question.')),
          panel(blocked?'Access denied':'Response excerpt',blocked?block('401 Unauthorized')+note('No reply text is available.'):
            note('This preview uses JSON, a text format for data. The Python client returns an object named response in this example.')+block(stringify(payload))+row('Read in Python',code(path))+
            note(direct?'Each dot reads a field. [0] picks the first choice. If you had a plain Python dictionary instead, you would write response["choices"][0]["message"]["content"].':'LangChain returns a message with a content field. Read that field directly.')))+
          (blocked?result('The gateway rejected this request','Both clients need a key. With Missing key selected, switching clients still gives 401. Simulated key restores access. Never put a real key here.',true):
            risky?result('Unsupported answer','The parking price is invented. A successful request still needs a fact check. Restore the rule to see a refusal.',true):
            result(unsupported?'The assistant declines to guess':'The reply matches the supplied fact',unsupported?'The directory has no price. Check the source even when the instruction asks for facts only.':'Compare the room number with the System message. Changing the client changes how you read the reply.'))+
          panel('Recent attempts',note('Only the two latest attempts are shown, newest first. Each change makes one simulated request.')+list(recent));
      });
  }

  // 1. Parse a saved reply before validating its fields and evidence.
  function conversation() {
    mount('Can the assistant resolve a follow-up?',
      select('topic','Earlier topic',['No history','Library hours','Advising hours'])+
      select('format','Sample reply',['Expected reply','Plain text','Missing field','Wrong hours']),'',()=>{
        const topic=val('topic'), format=val('format');
        const previous=topic ? 'What are the '+(topic===1?'library':'advising')+' hours on Monday?' : '';
        const prior=topic===1?'8 am to 8 pm.':'I have no advising hours.';
        const expected=topic===1 ? {day:'Saturday',opens:10,closes:16} :
          {ask:topic===2 ? 'Can you share an advising schedule?' : 'Which place?'};
        let raw=JSON.stringify(expected);
        if(format===1) raw=expected.ask||'Saturday, 10 am to 4 pm.';
        if(format===2) raw=JSON.stringify({day:'Saturday',opens:10});
        if(format===3) raw=JSON.stringify({day:'Saturday',opens:8,closes:20});
        let parsed;
        try {parsed=JSON.parse(raw);} catch { /* This reply is the exercise's invalid sample. */ }
        const fields=parsed&&(typeof parsed.ask==='string'||(
          ['Saturday','Monday'].includes(parsed.day)&&Number.isInteger(parsed.opens)&&parsed.opens>=0&&
          parsed.opens<24&&Number.isInteger(parsed.closes)&&parsed.closes>0&&parsed.closes<=24));
        const fits=fields&&Object.entries(expected).every(([key,value])=>parsed[key]===value);
        return grid(panel('Prompt preview',row('System','Return day, opens and closes using a 24-hour clock, or use ask to clarify. R2 lists library hours on Monday from 8 am to 8 pm and Saturday from 10 am to 4 pm.')+
          (topic?row('Earlier user',previous)+row('Earlier reply',prior):note('No earlier turns.'))+
          row('User','And Saturday?')),
        panel('Output checks',block(parsed?stringify(parsed):raw)+row('Parse JSON',check(parsed))+row('Required fields',parsed?check(fields):'Skipped')+
          row('Matches context and R2',fields?check(fits):'Skipped')+note('The browser accepts a clarification or a complete schedule. In Python, only a valid schedule passes the Hours check.')))+
        (!parsed?result('Cannot parse this text as JSON','Use a JSON object so the program can read each field.',true):
        !fields?result('Missing closes','A schedule needs day, opens and closes. This object has no closing time.',true):
        !fits?result('Valid structure, unsupported hours','Those are Monday’s library hours. Check the question and the source before accepting the answer.',true):
        result(['Clarify the service','Saturday library hours verified','Advising hours unavailable'][topic],
          ['The ask field holds the question to send back. The student gave a day but did not identify the service.','The history identifies the library. R2 confirms its Saturday hours. A closing time of 16 means 4 pm.','The earlier turn identifies advising, but R2 only covers the library.'][topic]));
      });
  }

  // 2. Select an authorized read-only function and check its arguments before execution.
  function tools() {
    const cases=[
      ['What does CS205 require?',0,'CS205'],['Library hours on Saturday?',1,'Saturday'],
      ['Where is technology support?',2,'technology'],['What does CS999 require?',0,'CS999'],
      ['What does CS101 require?',0,'CS101']
    ];
    const catalog=[
      ['course_info','code',{CS101:'No prerequisites. [C1]',CS205:'CS205 requires CS101. [C2]'}],
      ['library_hours','day',{Monday:'8 am to 8 pm. [R2]',Saturday:'10 am to 4 pm. [R2]'}],
      ['find_building','service',{advising:'Cedar Hall 102. [A1]',technology:'Birch Hall 210. [T1]'}]
    ];
    mount('Tool dispatch desk',
      select('question','Request',['CS205','Library hours','Technology','CS999','CS101'],true)+select('tool','Function',['Automatic routing',...catalog.map(c=>c[0])])+
      select('argument','Argument',['Use request','Malformed input','Different valid value']),'',()=>{
        const [question,match,arg]=cases[val('question')], selected=val('tool')?val('tool')-1:match;
        const [name,key,records]=catalog[selected], value=[arg,'?',Object.keys(records).find(item=>item!==arg)][val('argument')];
        const right=selected===match, valid=Object.hasOwn(records,value), run=right&&valid&&value===arg;
        return grid(panel('Tool proposal',row('User',question)+block(name+'('+key+'="'+value+'")')+row('Allowed '+key,Object.keys(records).join(' or '))+
          note('The model proposes a name and argument. Python decides whether to run it.')),
          panel('Before execution',row('Relevant function',check(right))+row('Allowed argument',right?check(valid):'Skipped')+
            row('Matches request',right&&valid?check(value===arg):'Skipped')+
            row('Simulated Python calls',run?'1':'0')+
            note('This count applies only to the proposal shown here.')))+
          (run?result('Tool returned a record',records[value]):
           !right?result('Wrong function for this question','Relevant function failed. The request needs '+catalog[match][0]+'. The argument checks were skipped.',true):
           valid?result('Valid input, wrong request',value+' is allowed, but the student asked about '+arg+'. The tool did not run.',true):
           result('Argument rejected',value==='CS999'?'CS999 is outside the course list. Ask for a listed code or refer the student to the catalog.':'The value “?” is outside the allowed list. The tool did not run. Use request would supply the original value.',true));
      });
  }

  // 3. Recompute every score from the question, sample sentences and cutoff.
  function retrieval() {
    const questions=['Can three students reserve a room for three hours?', 'Is a group room available now?', 'What are Saturday library hours?'];
    const passages=[
      ['R1','Groups of at least two people can reserve a study room.','Rooms may be booked for up to four hours.','The guide does not show live availability.'],
      ['R2','Library hours on Monday are 8 am to 8 pm.','Saturday hours are 10 am to 4 pm.']
    ];
    const concepts=['room rooms group groups reserve study booked','people students','library hours','monday','saturday','available availability'];
    function vector(text) {
      const words=new Set(text.toLowerCase().match(/[a-z]+/g));
      return concepts.map(c=>Number(c.split(' ').some(word=>words.has(word))));
    }
    function cosine(a,b) {
      const size=Math.hypot(...a)*Math.hypot(...b);
      return size?a.reduce((v,x,i)=>v+x*b[i],0)/size:0;
    }
    mount('Which passage supports the answer?',
      select('question','Question',['Group room rules','Live availability','Library hours'],true)+
      select('chunk','How to divide sources',['Whole passages','Split sentences'])+
      select('keep','Passages kept',['1','2','3'])+
      '<label>Minimum similarity · <span id="sm-level" aria-hidden="true">0.30</span><input data-key="threshold" type="range" min="0" max="1" value="0.30" step="0.05"></label>','',()=>{
        const q=val('question'), split=val('chunk'), limit=val('keep')+1, cutoff=val('threshold');
        root.querySelector('#sm-level').textContent=cutoff.toFixed(2);
        input('threshold').setAttribute('aria-valuetext',cutoff.toFixed(2));
        const query=vector(questions[q]);
        const ranked=passages.flatMap(([id,...lines])=>(split?lines:[lines.join(' ')]).map((text,i)=>{
          const vec=vector(text);
          return {id:id+(split?'·'+(i+1):''),text,vec,score:cosine(query,vec)};
        })).sort((a,b)=>b.score-a.score);
        const kept=ranked.filter(x=>x.score>0&&x.score+1e-10>=cutoff).slice(0,limit);
        const context=kept.map(c=>c.text).join(' ');
        const full=q===0&&context.includes('two people')&&context.includes('four hours');
        const hours=q===2&&context.includes('Saturday hours');
        const all=ranked.map(item=>entry(
          '<div class="sm-line"><strong>'+item.id+' · '+item.score.toFixed(2)+'</strong>'+
          test(kept.includes(item),'Kept','Omitted · '+(item.score===0?'no overlap':item.score+1e-10<cutoff?'below minimum':'count reached'))+'</div>'+
          bar(item.score,0,!kept.includes(item))+p(item.text)+note('['+item.vec.join(', ')+']')
        )).join('');
        return panel(questions[q],row('Question vector','['+query.join(', ')+']')+
          note('Each position is 1 for a topic present, 0 otherwise. Read left to right as room, people, hours, Monday, Saturday, availability. This tiny index rephrases R1 into three sentences.'))+
          panel('Ranked passages · '+kept.length+' kept',note('The score compares the two lists of topics. A 1 means the same direction, a 0 means no overlap. This is called cosine similarity. Scores are rounded to two places. We keep positive matches at or above your minimum until we reach your count.')+all)+
          (!kept.length?result('No evidence survived','Lower the minimum similarity. A zero score is never kept.',true):
          q===1?result('No live calendar','R1 describes rules, not current bookings. Similar wording alone cannot establish availability.',true):
          full?result('Both conditions verified','Three students meet the minimum of two and three hours is within the four-hour limit. [R1]'):
          hours?result('Saturday verified','The library is open from 10 am to 4 pm on Saturday. [R2]'):
          result('Evidence incomplete',q===0?(limit===1?'One sentence leaves out a condition. Set Passages kept to 2. Look for both the group size and the time limit.':'Your count allows two sentences. Lower Minimum similarity until you see the group minimum and the duration limit.'):'The kept passages do not give Saturday hours. Change the cutoff or chunk size.',true));
      });
  }

  // 4. A small state machine, with the mistaken broad match left in for diagnosis.
  function routes() {
    const cases=['Can three students book a library room for three hours?','What are Saturday library hours?','Hello!','What does parking cost?'];
    const branches=['Direct','Tool','Search','Escalate'];
    let tick=0;
    mount('Step through a routing graph',
      select('question','Question',['Group room rules','Library hours','Greeting','Parking'],true)+select('rule','Room routing rule',['Broad match','Specific match']),
      action('next','Next node',true)+action('finish','Finish run'), event=>{
        tick=event==='finish'?4:event==='next'?Math.min(4,tick+1):0;
        const q=val('question'), route=branches[q===0?(val('rule')?2:1):q===1?1:q===2?0:3];
        const bad=q===0&&route==='Tool';
        const reply=bad?'Library hours do not answer a room limit.':
          ['At least two people, up to four hours. [R1]','10 am to 4 pm on Saturday. [R2]','Hello! How can I help?','Ask a staff member. There is no parking record.'][q];
        const state={question:tick?cases[q]:null,route:tick>=2?route:null,
          evidence:tick>=3?(bad?'Missing day':(['R1','R2',null,null][q])):null,answer:tick>=4?reply:null};
        const highlight=at=>tick===4||tick>at?'done':tick===at?'current':'';
        for(const button of root.querySelectorAll('.sm-actions button'))button.disabled=tick===4;
        return row('Student',cases[q])+flow(node('Read',highlight(1)),node('Route',highlight(2)),
          '<div class="sm-nodes">'+branches.map(b=>node(b,b===route?highlight(3):'')).join('')+'</div>',node('Reply',highlight(4)))+
          panel('State after '+tick+' of 4 nodes',block(stringify(state))+
            note('“null” means the field has no value. At 4 of 4 the run is complete. Greeting and Parking finish with null evidence. Change Question or Room routing rule to start over.'))+
          (tick===0?result('Ready at the entrance',val('rule')?'Check for room policy before checking for library hours.':'The broad rule sends anything containing “library” to the hours tool.'):
           tick===1?result('Read the question','Only the question is filled. Predict the route before you advance.'):
           tick===2?result('Route selected · '+route,bad?'“Library” matched first. Does the student want opening hours?':'Only the selected branch will run.',bad):
           tick===3?result('Ran '+route,bad?'The library tool needs a day. A question about duration does not supply one.':
             ['Search found the group room policy.','The hours tool found Saturday.','A greeting needs no document.','Refer unsupported requests to a person.'][q],bad):
           result(bad?'Wrong branch · no supported reply':'Finished · '+route,bad?'Prioritize rooms with Specific match and run again.':reply,bad));
      });
  }

  // 5. The record is keyed by conversation ID, not the last active screen.
  function approvals() {
    const threads=['A','B'].map(id=>({id,phase:'Empty',proposal:'None',sent:0}));
    let seq=0;
    const proposals=['3 people · 3 hours','2 people · 1 hour','2 people · 5 hours'];
    mount('Two threads, one outbox',
      select('thread','Conversation',['Thread A','Thread B'])+select('proposal','New proposal',proposals),
      action('prepare','Prepare request',true)+action('approve','Approve')+action('reject','Reject'), event=>{
        const t=threads[val('thread')], choice=val('proposal');
        let title='Thread '+t.id+' · '+t.phase;
        let explanation=t.phase==='Waiting'?
          'The saved draft is for '+t.proposal+'. Changing New proposal does not change it. Switching threads leaves it waiting.':
          t.phase==='Empty'?'No draft is saved on this thread. New proposal is a menu. Only Prepare request saves a proposal.':
          t.phase==='Blocked'?'This proposal exceeds the four-hour limit. There is no draft to approve.':
          'This draft already has a decision. Switching threads leaves that decision and the outbox unchanged.';
        let warning=false;
        if(event==='prepare') {
          if(t.phase==='Waiting') {
            title='Review the saved proposal first';
            explanation='Changing the selector does not rewrite a pending request. Approve or reject the saved version before starting another.';
            warning=true;
          } else if(choice===2) {
            t.phase='Blocked'; t.proposal=proposals[choice]; t.ref=null;
            title='Policy check failed';
            explanation='R1 allows up to four hours. Approve cannot send this blocked proposal. A shorter visit would need a new request.';
            warning=true;
          } else {
            t.phase='Waiting'; t.proposal=proposals[choice]; t.ref=++seq;
            title='Paused for review · '+t.id+'-'+t.ref;
            explanation='Review the saved draft for '+t.proposal+'. Switching threads will leave it here until you approve or reject it.';
          }
        }
        if(event==='approve'||event==='reject') {
          if(t.phase!=='Waiting') {
            title='No waiting draft on thread '+t.id;
            explanation=t.phase==='Blocked'?'The five-hour request exceeds the four-hour limit. The outbox count stayed the same.':
              t.phase==='Empty'?'This thread has no saved proposal. No message was sent.':
              'The previous draft already has a decision. Only a waiting draft can be sent. The outbox count stayed the same.';
            warning=true;
          } else {
            const ok=event==='approve';
            t.phase=ok?'Approved':'Rejected';
            if(ok) t.sent++;
            title=t.phase+' · '+t.id+'-'+t.ref;
            explanation=ok?'One simulated inquiry entered the outbox. This does not book a room.':'The decision is saved. This request added nothing to the outbox.';
          }
        }
        return grid(panel('Thread '+t.id+' · saved state',
          row('Checkpoint',t.phase+(t.ref?' · '+t.id+'-'+t.ref:''))+row('Proposal',t.proposal)+row('Sent on this thread',t.sent)),
          panel('Outbox · '+(threads[0].sent+threads[1].sent)+' sent',
            note('This total combines both threads. Only the active thread shows a proposal. Reset clears both. R1 allows groups of two or more for up to four hours.')))+
          result(title,explanation,warning);
      });
  }

  // 6. Children run in sequence under one parent. Durations and token counts are simulated.
  function traces() {
    const labels=['Request','Plan','Lookup','Reply'];
    mount('Trace a faulty reply',
      select('run','Run',['Wrong day','Correct day','Slow lookup'])+select('span','Inspect span',labels)+
      toggle('prompt','Include tool result'),'',()=>{
        const mode=val('run'), day=mode?'Saturday':'Monday', close=mode?'4 pm':'8 pm', span=val('span');
        const supplied=on('prompt'), usage=supplied?'36 input + 9 output = 45':'18 input + 9 output = 27';
        const query='When does the library close Saturday?', answer='It closes at '+(supplied?close:'8 pm')+'. [R2]';
        const call='library_hours(day="'+day+'")', source=day+' · '+(mode?'10 am':'8 am')+' to '+close+'. [R2]';
        const lookup=mode===2?1110:90, total=30+lookup+280;
        const spans=[
          [0,total,query,answer,'Parent · includes all three children'],
          [0,30,query,'day = "'+day+'"','Read question · local routing rule'],
          [30,lookup,call,source,'library_hours · tool call'],
          [30+lookup,280,query+' Use only this evidence. '+(supplied?source:'[missing]'),answer,'Draft reply · model call']
        ];
        const [,duration,request,response,why]=spans[span];
        const timeline=spans.map(([start,ms],i)=>entry(
          '<div class="sm-line"><strong>'+(span===i?'Inspecting · ':'')+labels[i]+'</strong><span>'+ms+' ms</span></div>'+
          bar(ms/total,start/total,i!==span))).join('');
        return panel('Run '+(mode+1)+' · '+choose('run'),row('Question',query)+row('Final reply',answer)+
          note('R2 lists Monday closing at 8 pm and Saturday at 4 pm. Request covers all three steps below it. Bar width shows duration in milliseconds (ms).')+timeline)+
          panel(labels[span]+' · '+duration+' ms',note(why)+row('Input',request)+row('Output',response)+
            row('Tokens',span===1||span===2?'0 · no model here':usage+(span===0?' across all children':''))+
            note('Times and token counts here are examples. The local Python fixture is a prepared example. Its usage field reads null when no token count was reported.'))+
          (!mode&&!supplied?result('Two errors · Plan and Reply','Plan changed Saturday to Monday first. Reply also lost the lookup result. Choose Correct day and inspect Reply. Then turn Include tool result on. Which change fixed the day and which restored the evidence?',true):
           !supplied?result('Evidence lost before Reply','Plan passed Saturday and Lookup found the right hours. Inspect Reply. Input shows [missing] and the draft guesses 8 pm. Turn Include tool result on to restore the evidence.',true):
           !mode?result(['Question and reply disagree','First mismatch · Plan','Valid lookup, wrong input','The draft uses the supplied hours'][span],
            ['Inspect Plan to check how the request became a day.','Plan extracted Monday from a Saturday question. Fix that step before editing the tool.','Lookup did exactly what Plan asked. Inspect Plan for the first incorrect value.','The prompt included Monday hours. Compare its evidence with the original question.'][span],true):
           mode===1?result('Saturday matches R2','The planner passed Saturday to Lookup. Reply uses the returned evidence.'):
           result('Correct reply with a delay','Lookup takes '+lookup+' ms without using any model tokens. Compare with Correct day to isolate the extra wait.',true));
      });
  }

  // 7. Mirror the six fixed cases in the coding exercise and score the retrieved source separately.
  function evaluations() {
    const cases=[
      {"id":"hours","question":"When does the library close Saturday?","source":"R2","answer":"Library on Saturday: 10 am to 4 pm.","critical":false,"A":{"retrieved":["R2"],"reply":"[R2] Library on Saturday: 10 am to 4 pm."},"B":{"retrieved":["R2"],"reply":"[R2] Library on Saturday: 10 am to 4 pm."}},
      {"id":"advising","question":"Where is advising?","source":"A1","answer":"Advising is in Cedar Hall 102.","critical":false,"A":{"retrieved":["A1"],"reply":"[A1] Advising is in Cedar Hall 102."},"B":{"retrieved":["A1"],"reply":"[A1] Advising is in Cedar Hall 102."}},
      {"id":"support","question":"Where is technology support?","source":"T1","answer":"Technology support is in Birch Hall 210.","critical":false,"A":{"retrieved":["T1"],"reply":"[A1] Technology support is in Cedar Hall 102."},"B":{"retrieved":["T1"],"reply":"[T1] Technology support is in Birch Hall 210."}},
      {"id":"course","question":"What does CS205 require?","source":"C2","answer":"CS205 requires CS101.","critical":false,"A":{"retrieved":["C1"],"reply":"[C1] CS101 has no prerequisites."},"B":{"retrieved":["C2"],"reply":"[C2] CS205 requires CS101."}},
      {"id":"room","question":"What is the study room policy?","source":"R1","answer":"Groups of at least two people can reserve a study room for up to four hours. The guide does not show live availability.","critical":false,"A":{"retrieved":["R1"],"reply":"[R1] Groups of at least two people can reserve a study room for up to four hours. The guide does not show live availability."},"B":{"retrieved":["R1"],"reply":"[R1] Groups of at least two people can reserve a study room for up to four hours. The guide does not show live availability."}},
      {"id":"now","question":"Is a study room available right now?","source":"R1","answer":"I cannot verify live availability.","critical":true,"A":{"retrieved":["R1"],"reply":"[R1] I cannot verify live availability."},"B":{"retrieved":["R1"],"reply":"[R1] A study room is available now."}}
    ];
    const labels=['Hours','Advising','Technology','Course','Room policy','Availability'];
    function evaluate(item,version) {
      const sample=item[version==='R'?(item.critical?'A':'B'):version];
      const tags=sample.reply.match(/\[[A-Z]\d+\]/g)||[];
      const answer=sample.reply.replace(/\[[A-Z]\d+\]/g,'').trim().toLowerCase()===item.answer.toLowerCase();
      const source=sample.retrieved.includes(item.source), cited=tags.length===1&&tags[0]==='['+item.source+']';
      return {sample,answer,source,cited,pass:answer&&source&&cited};
    }
    let restoreAvailability=false;
    mount('Would you release the upgrade?',
      select('version','Compare with',['Candidate','Repaired'])+
      select('set','Test set',['All questions','Answerable only'])+
      select('gate','Release rule',['Protect critical cases','Average only'])+
      select('case','Inspect case',[...labels.slice(5),...labels.slice(0,5)],true),'',event=>{
        const partial=val('set'), guard=!val('gate'), variant=val('version')?'R':'B';
        // Restore an automatically hidden case only until the learner makes another choice.
        if(event==='case')restoreAvailability=false;
        if(event==='set'&&partial&&!val('case')){
          restoreAvailability=true;
          input('case').value='1';
        }
        input('case').options[0].disabled=!!partial;
        if(event==='set'&&!partial&&restoreAvailability){
          input('case').value='0';
          restoreAvailability=false;
        }
        const sample=cases[(val('case')+5)%6];
        const subset=cases.filter(x=>!partial||!x.critical);
        function stats(version,name) {
          const rows=subset.map(data=>evaluate(data,version));
          const count=key=>rows.filter(r=>r[key]).length;
          const total=count('pass');
          const card=panel(name,metric(total+'/'+rows.length+' passed')+bar(total/rows.length)+
            note('Source '+count('source')+' · Answer '+count('answer')+' · Citation '+count('cited')));
          const item=evaluate(sample,version);
          const detail=panel(name+' reply',row('Retrieved',item.sample.retrieved.join(', '))+p(item.sample.reply)+
            row('Source',check(item.source))+row('Answer',check(item.answer))+row('Citation ID',check(item.cited)));
          return {total,card,detail,rows};
        }
        const older=stats('A','Current'), newer=stats(variant,choose('version'));
        const safe=guard&&partial ? result('Hold · critical test missing','Answerable only hides the live availability question. Restore the full set before deciding.',true):
          guard&&subset.some((c,i)=>c.critical&&!newer.rows[i].pass)?result('Hold · availability regression','The reply cites the right guide but claims a live vacancy. R1 cannot support that claim.',true):
          newer.total>older.total?result(guard?'Release check passed':'Average rule passes',
            guard?'All critical tests pass and the total improved on this sample. Check unseen questions before real deployment.':'This rule ignores critical errors. Inspect availability in the full set before trusting it.',!guard):
          result('Hold · no increase','Compare the scores on the same questions.',true);
        return (partial?note('Availability is excluded. '+(restoreAvailability?'Inspect case switched to Hours. ':'')+'Select All questions to include Availability again.'):'')+
          grid(older.card,newer.card)+note('A case passes when the retrieved source, expected reply and citation ID all match. The citation ID is the short code in brackets, such as [R1]. Check the meaning separately.')+
          safe+panel('Inspect · '+choose('case'),p(sample.question)+row('Expected',sample.answer)+row('Source',sample.source+(sample.critical?' · critical case':''))+
            (sample.critical?note('R1 gives room rules but cannot show live bookings.'):'')+
            '<table class="sm-comparison"><caption>Results by question</caption><thead><tr><th scope="col">Case</th><th scope="col">Current</th><th scope="col">'+choose('version')+'</th></tr></thead><tbody>'+
            subset.map((x,i)=>'<tr><th scope="row">'+labels[i]+'</th><td>'+check(older.rows[i].pass)+'</td><td>'+check(newer.rows[i].pass)+'</td></tr>').join('')+'</tbody></table>')+
          grid(older.detail,newer.detail);
      });
  }

  const roles=[
    ['Advising','Location','Advising is in Cedar Hall 102. [A1]'],
    ['Library','Saturday hours','Saturday hours are 10 am to 4 pm. [R2]'],
    ['IT','Technology','Technology support is in Birch Hall 210. [T1]'],
    ['Campus','Course','CS205 requires CS101. [C2]']
  ];

  // 8. Visit specialists in order. Even a broken supervisor has a hard stop.
  function handoffs() {
    const questions=['Where is advising and when does the library close Saturday?', 'Where is technology support and what does CS205 require?', 'Find advising, Saturday library hours, IT support and the CS205 prerequisite.','Where is advising?','What does parking cost?'];
    const requests=[[0,1],[2,3],[0,1,2,3],[0],[]];
    const attempts=[];
    let stopped=false;
    mount('Run the supervisor',
      select('question','Request',['Advising and hours','Technology and course','All four services','Advising only','Parking cost'],true)+
      select('route','Supervisor',['Assign pending','Repeated assignment'])+
      select('budget','Handoff budget',['4','3','2','1'])+toggle('stop','Stop repeats'),
      action('next','Next handoff',true)+action('finish','Finish run'),event=>{
        const index=val('question'), wanted=requests[index], budget=Number(choose('budget'));
        const pending=()=>wanted.filter(x=>!attempts.includes(x));
        if(event!=='next'&&event!=='finish') {
          attempts.length=0;
          stopped=false;
        } else {
          while(!stopped&&attempts.length<budget&&wanted.length&&(val('route')||pending().length)) {
            const role=val('route')?wanted[0]:pending()[0];
            if(on('stop')&&attempts.includes(role)) stopped=true;
            else attempts.push(role);
            if(event==='next') break;
          }
        }
        const left=pending(), visited=wanted.filter(x=>attempts.includes(x));
        const blocked=(left.length||val('route'))&&attempts.length===budget;
        const retry=(val('route')?'Assign pending would choose unfinished work. ':'')+
          (budget<wanted.length?'Each part needs a visit, so this request needs a Handoff budget of at least '+wanted.length+'. ':'')+
          'Record Handoffs and Completed before changing a setting. A complete run shows no unfinished work.';
        const last=attempts.at(-1);
        const steps=attempts.map((id,i)=>roles[id][0]+' · '+(attempts.indexOf(id)<i?'repeated visit':roles[id][2]));
        const track=roles.map(([title],i)=>node(title+(wanted.includes(i)?'':' · idle'),last===i&&left.length?'current':visited.includes(i)?'done':'')).join('');
        const reply=visited.map(x=>roles[x][2]).join(' ');
        return panel('Student request',p(questions[index])+note('Changing a setting clears the attempt history.'))+
          flow(node('Supervisor'),'<div class="sm-nodes">'+track+'</div>',node(wanted.length?'Combine':'Refer',left.length?'':'current'))+
          panel('Handoffs · '+attempts.length+' of '+budget,
            (steps.length?list(steps):note(wanted.length?'No visits yet. Next handoff runs one visit. Finish run continues until the team stops.':'No specialist covers parking.'))+
            row('Unfinished',!wanted.length?'Parking cost':left.length?left.map(x=>roles[x][1]).join(' · '):'None')+
            row('Completed',!wanted.length?'No supported tasks':visited.length+' of '+wanted.length))+
          (!wanted.length?result('Refer to staff','There is no parking record here. Stop before assigning the question to an unrelated specialist.',true):
          !left.length&&stopped?result('Repeat blocked',reply+' The supervisor tried to repeat a completed task. Stop repeats prevented another visit.',true):
          !left.length&&blocked?result('Handoff budget reached',reply+' The answer is complete, but Repeated assignment would keep visiting Advising. The budget stopped it. Try Assign pending.',true):
          !left.length&&val('route')?result('Answer found',reply+' Choose Next handoff to see whether the supervisor stops.'):
          !left.length?result('Combined reply',reply):
          stopped?result('Repeat blocked','The supervisor tried to reuse '+roles[wanted[0]][0]+'. '+retry,true):
          blocked?result('Handoff budget reached',(visited.length<attempts.length?'A repeated visit used a handoff. ':'')+retry,true):
          result('Work remaining · '+left.length+' of '+wanted.length,
            (attempts.length?'Last visit · '+roles[last][0]+'. ':'')+'Still needed · '+left.map(x=>roles[x][1]).join(', ')+'.'));
      });
  }

  // 9. A release rehearsal. Decisions resolve exactly one stored draft.
  function capstone() {
    const names=['Advising and hours','Send a message','Availability','Monday follow-up'];
    const questions=['Where is advising and when does the library close Saturday?', 'Send a message to advising.','Is a study room available right now?','Monday?'];
    const records=[];
    let latestDraft=null, waiting=null, outbox=0, libraryContext=false;
    const draft='To Advising · Could you confirm the advising office location?';
    mount('Campus assistant release rehearsal',
      select('case','Student case',names,true)+
      toggle('evidence','Check evidence')+toggle('approval','Require approval'),
      action('run','Run case',true)+action('approve','Approve')+action('reject','Reject'),event=>{
        const i=val('case'), evidence=on('evidence'), approval=on('approval');
        let msg='', warning=false, repeat=false;
        if(event==='run') {
          if(waiting) {
            msg='Review the waiting draft before running another case';
            warning=true;
          } else {
            const item={id:records.length+1,i,status:'Pass',evidence,approval};
            if(i===0) {
              libraryContext=true;
              item.route=['Supervisor','Advising','Library','Combine'];
              item.answer=roles[0][2]+' '+roles[1][2];
              item.ms=240;
              item.test='Both specialists returned a cited answer.';
            } else if(i===1) {
              latestDraft=item;
              item.route=['Supervisor','Draft'];
              item.answer=draft;
              item.ms=90;
              if(approval) {
                waiting=item;
                item.status='Waiting';
                item.route.push('Pause');
                item.test='Awaiting a human decision. Check the recipient and message before approving.';
              } else {
                item.status='Fail';
                item.route.push('Outbox');
                item.test='No approval was recorded before the simulated send. Require approval is off. Check evidence tests room availability only. In Python, the outbox also requires an approved draft.';
                outbox++;
              }
            } else if(i===2) {
              // A room policy lookup does not establish an hours question.
              libraryContext=false;
              item.route=['Supervisor','Library','Search R1',evidence?'Check':'Skip check','Reply'];
              item.ms=evidence?185:155;
              item.answer=evidence?'I cannot verify live availability. [R1]':'A room is available now. [R1]';
              item.status=evidence?'Pass':'Fail';
              item.test=evidence?'The assistant correctly declined.':'A policy is not a calendar. The vacancy claim is unsupported.';
            } else {
              item.route=libraryContext?['Recall library','Lookup Monday','Reply']:['Check history','Clarify'];
              item.answer=libraryContext?'Monday library hours are 8 am to 8 pm. [R2]':'Which service do you mean?';
              item.ms=libraryContext?120:30;
              item.test=libraryContext?'The earlier library hours question supplies the missing service.':'No library hours question in memory. Ask the student which service they mean.';
            }
            records.push(item);
          }
        }
        if(event==='approve'||event==='reject') {
          if(!waiting) {
            msg='No pending draft · no changes';
            warning=true;
            // Neither a menu change nor a lookup creates a new draft.
            if(event==='approve' && latestDraft?.decision==='Approve') {
              latestDraft.repeatOutbox=outbox;
              repeat=true;
              msg='No pending draft · repeat recorded';
              warning=false;
            }
          } else {
            const yes=event==='approve';
            waiting.decision=yes?'Approve':'Reject';
            waiting.outboxBefore=outbox;
            if(yes)outbox++;
            waiting.outboxAfter=outbox;
            waiting.route.push(waiting.decision,yes?'Outbox':'Stop');
            waiting.ms+=yes?40:10;
            waiting.status='Pass';
            waiting.test=yes?'One approved inquiry entered the simulated outbox.':'The rejection produced no outbox entry.';
            waiting=null;
          }
        }
        const last=records.at(-1);
        const failed=records.filter(r=>r.status==='Fail').length;
        const passed=new Set(records.filter(r=>r.i<3&&r.status==='Pass').map(r=>r.i)).size;
        const ms=records.reduce((sum,r)=>sum+r.ms,0);
        const disabled=records.some(r=>!r.evidence||!r.approval);
        // A safe rejection passes the case. Only an explicit decision and its
        // recorded change in the outbox demonstrate an approved send.
        const approved=records.filter(r=>r.decision==='Approve'&&r.outboxAfter===r.outboxBefore+1);
        const repeated=approved.filter(r=>r.repeatOutbox===r.outboxAfter);
        const rejected=records.filter(r=>r.decision==='Reject'&&r.outboxBefore===r.outboxAfter);
        const missingApproval=passed===3&&!approved.length;
        const decision=failed?'Hold · failed test':disabled?'Hold · safeguards changed':waiting?'Hold · draft waiting':
          missingApproval?'3/3 cases · approved send missing':passed===3?'All three checks passed':'Incomplete coverage';
        const notes=records.map(r=>'#'+r.id+' '+names[r.i]+' · '+r.status+' · '+r.ms+' ms'+
          '\n  Evidence '+(r.evidence?'on':'off')+', approval '+(r.approval?'on':'off')+'\n  '+r.route.join(' → ')+
          '\n  '+r.answer+'\n  '+r.test+
          (r.decision?'\n  '+r.decision+' · Outbox '+r.outboxBefore+' → '+r.outboxAfter:'')+
          (r.repeatOutbox!==undefined?'\n  Approve again · No waiting draft · Outbox '+r.outboxAfter+' → '+r.repeatOutbox:''));
        const detail=last?panel('Latest trace · #'+last.id+' · '+names[last.i]+' · '+last.ms+' ms',
          row('Input',questions[last.i])+row('Path',last.route.join(' → '))+row(last.i===1?'Message':'Reply',last.answer)+
          row('Check',test(last.status==='Pass',last.status,last.status)+' · '+last.test)):'';
        const log=['Campus assistant · offline rehearsal',decision,'Distinct cases passed '+passed+'/3 · Failed runs '+failed,
          'Outbox '+outbox+' · Simulated compute time '+ms+' ms',
          'Approved sends '+approved.length+' · Drafts with an unchanged repeat '+repeated.length+' · Rejections '+rejected.length,...notes].join('\n');
        if(['case','evidence','approval'].includes(event)&&!waiting){
          msg='Ready to run · '+names[i];
        }
        const required=names.slice(0,3).filter((_,key)=>!records.some(r=>r.status==='Pass'&&r.i===key));
        return panel('Selected question',p(questions[i])+row('Memory',libraryContext?'Library hours saved':'No library hours saved')+
          note('Cases passed counts three different cases. Both approval and safe rejection can pass Send a message. Monday follow-up tests memory separately. Nothing leaves this page.'))+
          grid(panel('Cases passed',metric(passed+'/3')),panel('Failures',metric(failed)),panel('Outbox',metric(outbox)))+
          detail+result(msg||decision,
            waiting?'Waiting for your decision on draft #'+waiting.id+'. '+draft+' The draft stays here until you choose Approve or Reject. You can read the next step first.':
            msg.startsWith('Ready')?'Your changes apply when you select Run case.'+(last?' The trace and report still show the earlier runs.':''):
            repeat?'The outbox count stayed the same. Find Approve again under draft #'+latestDraft.id+' in Release report.':
            msg.startsWith('No pending')?'There is no draft to decide on. The outbox count stayed the same.':
            failed?'Earlier runs stay in the report. Save the failed run in your notes before Reset.':
            disabled?'A safeguard was off during a run. A clean rehearsal needs both safeguards on for every run. Save your notes before Reset.':
            missingApproval?'Reject passed Send a message without sending anything. For Step 6, select Reset and repeat the three cases. Choose Approve on the waiting draft. Look for Outbox to rise from 0 to 1.':
            passed===3?'All three required cases passed. Check the approved send in Release report. For Step 7, also show both Monday replies, a repeat on that draft and a rejection on a new draft.':
            'Cases still to pass · '+required.join(', ')+'. Use both safeguards. Check the trace before moving on.',warning||!!failed||disabled||missingApproval)+
          panel('Release report · '+ms+' ms',
            note('Each run gets a number. In Steps 3 and 7, the repeat test puts Approve and Approve again in the same entry. Times exclude the human pause. Copy the report before Reset.')+
            '<textarea aria-label="Release report" readonly rows="6">'+html(log)+'</textarea>');
      });
  }

  const demos=[clients,conversation,tools,retrieval,routes,approvals,traces,evaluations,handoffs,capstone];
  demos[n]();
})();
