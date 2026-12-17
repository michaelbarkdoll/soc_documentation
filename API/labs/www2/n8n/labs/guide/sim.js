/* Offline teaching simulation. None of the inputs leave this document.
   Every execution owns its output snapshot. Changing a control does not
   rewrite an earlier run or approve a waiting draft. */
(() => {
  'use strict';
  const root = document.getElementById('sim');
  if (!root) return;
  const lab = Number(root.dataset.scenario);
  if (!Number.isInteger(lab) || lab < 0 || lab > 9) return;
  const events = {
  "urgent": {
    "id": "AV-101",
    "text": "Projector is dark. Exam in 10 minutes.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": true,
    "category": "classroom",
    "confidence": 0.98,
    "fault": "none"
  },
  "support": {
    "id": "IT-102",
    "text": "Printer queue is stuck.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": false,
    "category": "support",
    "confidence": 0.94,
    "fault": "none"
  },
  "malformed": {
    "id": "",
    "text": "The form is missing an ID.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": false,
    "category": "support",
    "confidence": 0.94,
    "fault": "none"
  },
  "ambiguous": {
    "id": "AV-103",
    "text": "Can someone help with a room?",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": false,
    "category": "classroom",
    "confidence": 0.45,
    "fault": "none"
  },
  "bad": {
    "id": "IT-104",
    "text": "The model returned an unsupported category.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": false,
    "category": "unknown",
    "confidence": 0.99,
    "fault": "none"
  },
  "missing": {
    "id": "EX-105",
    "text": "Who handles event signs?",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": false,
    "category": "other",
    "confidence": 0.98,
    "fault": "none"
  },
  "rate": {
    "id": "AV-106",
    "text": "Projector is dark. Exam in 10 minutes.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": true,
    "category": "classroom",
    "confidence": 0.98,
    "fault": "rate"
  },
  "timeout": {
    "id": "AV-107",
    "text": "Projector is dark. Exam in 10 minutes.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": true,
    "category": "classroom",
    "confidence": 0.98,
    "fault": "timeout"
  },
  "persistent": {
    "id": "AV-108",
    "text": "Projector is dark. Exam in 10 minutes.",
    "timestamp": "2026-09-14T08:50:00-05:00",
    "urgent": true,
    "category": "classroom",
    "confidence": 0.98,
    "fault": "persistent"
  }
};
  const handbook = [
  {
    "category": "classroom",
    "policy": "AV-1",
    "advice": "Check the projector input."
  },
  {
    "category": "support",
    "policy": "IT-1",
    "advice": "Restart the print queue."
  }
];
  const batch = [
  {
    "id": "AV-101",
    "urgent": true,
    "category": "classroom",
    "expected": "Urgent",
    "status": "sent"
  },
  {
    "id": "IT-102",
    "urgent": false,
    "category": "support",
    "expected": "Support",
    "status": "sent"
  },
  {
    "id": "AV-103",
    "urgent": false,
    "category": "other",
    "expected": "Review",
    "status": "pending"
  },
  {
    "id": "IT-104",
    "urgent": false,
    "category": "unknown",
    "expected": "Review",
    "status": "pending"
  },
  {
    "id": "AV-108",
    "urgent": true,
    "category": "classroom",
    "expected": "Urgent",
    "status": "failure"
  },
  {
    "id": "AV-101",
    "urgent": true,
    "category": "classroom",
    "expected": "Urgent",
    "status": "duplicate"
  }
];
  const html = value => String(value).replace(/[&<>"']/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[x]));
  const renderJSON = value => '<pre>'+html(JSON.stringify(value,null,2))+'</pre>';
  const field = k => root.querySelector('[data-field="'+k+'"]');
  const value = k => field(k).value.trim();
  const opt = options => Object.entries(options).map(([key,name])=>'<option value="'+key+'">'+html(name)+'</option>').join('');
  const menu = (key,label,options,wide=false) => '<label'+(wide?' class="stretch"':'')+'>'+label+'<select data-field="'+key+'">'+opt(options)+'</select></label>';
  const txt = (key,label,text,count=40,wide=false) => '<label'+(wide?' class="stretch"':'')+'>'+label+'<input data-field="'+key+'" autocomplete="off" maxlength="'+count+'" type="text" value="'+html(text)+'"></label>';
  const flag = checked => '<label class="sm-toggle"><input data-field="urgent" type="checkbox"'+(checked?' checked':'')+'>Urgent flag</label>';
  const action = (key,name,style='') => '<button type="button" data-action="'+key+'" class="'+style+'">'+name+'</button>';
  const available={classroom:'classroom',support:'support',other:'other'};
  const faults={timeout:'Timeout once',rate:'Rate limit once',persistent:'Persistent failure',urgent:'No fault'};
  const caseLabels={urgent:'Urgent projector',support:'Ordinary support',malformed:'Missing ID',ambiguous:'Low confidence',bad:'Bad prediction',missing:'Missing policy',rate:'Rate limit once',timeout:'Timeout once',persistent:'Persistent failure'};
  const names=[
    'Run one ticket','Two sources, one format','Choose a queue','Read the gateway reply',
    'Check a prediction','Match a handbook entry','Review a draft','Test the retry limit',
    'Compare six recorded requests','Run the service desk'
  ];
  const intro=[
    'Run sends one item through the workflow. Select a node to compare what it received with what it returned.',
    'Compare one ticket in two formats. This page runs one source at a time with AV-101. The n8n project runs both sources together with AV-101 and IT-102.',
    'Keep Urgent flag checked in Steps 1 and 2. In Step 3, clear the check mark to test Route. Leave the box unchecked in Step 4.',
    'Choose a saved response to practice reading its status and body. No API key belongs here.',
    'Test a prediction for IT-102, the printer request. The category and score come from the example prediction. Staff can set the Urgent flag separately.',
    'Join a ticket to a handbook entry using its category. A draft is only a suggestion for a person to review.',
    'Run to prepare a draft. It stays pending until you decide. Follow the step above to see when to wait, approve or reject.',
    'Run, approve and run again. Reset before testing another fault. This page starts with a timeout on AV-107. The n8n project starts with a rate limit on AV-106.',
    'Urgency first is the working rule. Ignore urgency tests a different rule. Misroute support reproduces the editor starter. Inspect row changes the preview only.',
    'Run a case and inspect its result. If this step calls for a decision, review the draft, decide and run the same case again.'
  ];
  const iconPaths={
    start:'M7 4l13 8-13 8z',
    edit:'M4 20l5-1L21 7l-4-4L5 15z M14 6l4 4',
    branch:'M4 12h5q3 0 3-3V7q0-2 3-2h5m-3-3 3 3-3 3M9 12q3 0 3 3v2q0 2 3 2h5m-3-3 3 3-3 3',
    http:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M3 12h18 M12 3q-9 9 0 18 9-9 0-18',
    book:'M12 6Q6 4 3 5v13q3-1 9 1 6-2 9-1V5q-3-1-9 1v13',
    approve:'M3 12l6 6L21 6',
    check:'M5 18h14M6 14V9m6 5V4m6 10v-3'
  };
  const icon = type => '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.9"><path d="'+iconPaths[type]+'"/></svg>';
  function fields(){
    const id=txt('id','Ticket ID',events.urgent.id,18);
    const text=txt('text','Request text',events.urgent.text,84,true);
    const urgent=flag(true);
    switch(lab){
      case 0:return id+txt('timestamp','Received at',events.urgent.timestamp,34)+text;
      case 1:return menu('source','Source',{form:'Form',csv:'CSV row'})+id+
        menu('mapping','ID mapping',{mapped:'Read the item',fixed:'Fixed AV-101'},true);
      case 2:return urgent+menu('category','Category',{...available,unknown:'unknown'});
      case 3:return menu('reply','Saved response',{ok:'200 · Saved reply',bad:'200 · Wrong field',denied:'401 · Access denied',rate:'429 · Slow down'},true);
      case 4:return menu('category','Category',{support:'support',classroom:'classroom',other:'other',unknown:'unknown'})+
        txt('confidence','Confidence','0.94',12)+flag(false);
      case 5:return menu('category','Category',available,true);
      case 6:return '';
      case 7:return menu('fault','Delivery test',faults,true);
      case 8:return menu('rule','Queue rule',{priority:'Urgency first',wrong:'Ignore urgency',starter:'Misroute support'})+
        menu('row','Inspect row',Object.fromEntries(batch.map((r,i)=>[i,(i+1)+' · '+r.id])));
      case 9:return menu('case','Ticket case',caseLabels,true);
    }
  }
  const hasReview=[6,7,9].includes(lab);
  const formRecord=t=>({ticketId:t.id,message:t.text,submittedAt:t.timestamp});
  const core=t=>({id:t.id,text:t.text,timestamp:t.timestamp});
  const ticket=()=>events[lab===9?value('case'):lab===7?value('fault'):'urgent'];
  const classify=t=>t.urgent?'Urgent':t.category==='support'?'Support':'Review';
  const isValid=t=>Object.hasOwn(available,t.category)&&Number.isFinite(t.confidence)&&t.confidence>=.8&&t.confidence<=1;
  const getPolicy=t=>handbook.find(h=>h.category===t.category);
  const policyDraft=(t,h)=>({...t,policy:h.policy,draft:'['+h.policy+'] '+h.advice});
  let history, selected, ledger, outbox, inspected, display, status;
  function simulation(){
    const s={nodes:[],name:'',explain:'',warning:false,attempts:0,outcome:'',id:'AV-101',label:'',queue:''};
    let last={};
    const add=(name,type,output,reason,input=last)=>{
      s.nodes.push({name,type,output,input,reason});
      last=output;
      return output;
    };
    const end=(headline,detail,outcome='',warning=false)=>{
      Object.assign(s,{name:headline,explain:detail,outcome,warning,outbox:outbox.size,number:history.length+1});
      return s;
    };
    add('Start','start',{},'One click starts a run. The empty braces represent an item with no fields yet.',null);
    if(lab===0){
      const t={id:value('id'),text:value('text'),timestamp:value('timestamp')};
      s.id=t.id;
      s.label=t.text;
      add('Ticket','edit',t,'Edit Fields creates three named values. The time records when the request arrived.');
      if(!t.id)return end('Ticket ID is empty','The step finished, but staff cannot reliably track this item. Restore AV-101.','',true);
      if(!t.text||!t.timestamp)return end('Incomplete ticket','An empty value still appears in Output. Fill in the missing field and run again.','',true);
      return end('Ticket created','Open Ticket to see id, text and timestamp together. No reply has been sent.');
    }
    if(lab===1){
      const t={...core(events.urgent),id:field('id').value};
      const form=value('source')==='form',fixed=value('mapping')==='fixed';
      const input=add(form?'Form':'CSV row','edit',form?formRecord(t):t,'These are the original field names for this source. The simulator starts with one row.');
      const clean={id:fixed?'AV-101':(form?input.ticketId:input.id).trim(),text:form?input.message:input.text,timestamp:form?input.submittedAt:input.timestamp};
      s.id=clean.id;
      s.label=(form?'Form':'CSV row')+' · '+(fixed?'fixed':'mapped');
      add('Both arrivals','branch',input,'The n8n project appends two items here. The simulator follows just the selected one.');
      add('Normalize','edit',clean,fixed?'Fixed text writes AV-101 on every item. It can hide a missing ID.':form?'The expression {{ $json.ticketId }} reads this form item. The new field name is id.':'The expression {{ $json.id }} reads id from this CSV row.');
      add('Has ID?','branch',clean,clean.id?'True. An ID is present. This test cannot tell whether it was copied correctly.':'False. The ID is empty. Pass the whole item to Missing ID.');
      add(clean.id?'Ready':'Missing ID','approve',{...clean,status:clean.id?'ready':'missing-id'},clean.id?'The normalized record can move on. Compare it with the original.':'Keep the ticket for a person to fix. Do not invent a new ID.',clean);
      if(fixed)return end('Fixed value passed the check','The output uses AV-101 even when the input changes. Choose Read the item and rerun.','',true);
      return clean.id?end('Ready','Both sources can now use the same three field names.'):end('Missing ID','The false branch preserves this ticket for correction.','',true);
    }
    if(lab===2||lab===4){
      const category=value('category'),urgent=field('urgent').checked;
      const conf=lab===4?value('confidence'):'';
      const score=conf&&Number.isFinite(Number(conf))?Number(conf):null;
      const t=lab===4?{...core(events.support),urgent,category,confidence:score}:{...core(events.urgent),urgent,category};
      s.id=t.id;
      s.label=category+' · '+(urgent?'urgent':lab===4?conf||'missing score':'ordinary');
      add(lab===2?'Ticket':'Prediction','edit',t,'The urgent flag is a separate input from the category.');
      add('Urgent?','branch',t,urgent?'True. The ticket goes directly to Urgent.':'False. Check the category for this ordinary ticket.');
      let dest='Urgent',why='The urgent flag takes priority over the predicted label. '+(lab===4?'IT-102 goes straight to Urgent without a category or score check.':'AV-101 skips Route.');
      if(!urgent&&lab===2){
        dest=classify(t);
        why=dest==='Support'?'The category is exactly support.':'The switch has no matching support rule. Send this request to a person.';
        add('Route','branch',t,why,t);
      }
      if(!urgent&&lab===4){
        dest=isValid(t)?'Accepted':'Review';
        why=!Object.hasOwn(available,category)?'Only classroom, support and other are allowed.':
          score===null?'A numeric confidence score is required.':score<0||score>1?'The score must be between 0 and 1.':
          score<.8?'Confidence is below 0.80. Ask a person to check.':'The label is allowed and the score is between 0.80 and 1, inclusive.';
        add('Valid?','branch',t,(dest==='Accepted'?'True. ':'False. ')+why,t);
      }
      add(dest,'approve',dest==='Accepted'?{...t,status:'accepted'}:{...t,queue:dest},why,t);
      return end(dest,why,'',dest==='Review');
    }
    if(lab===3){
      const choice=value('reply'), t=core(events.urgent);
      s.label=field('reply').selectedOptions[0].text;
      const statusCode={ok:200,bad:200,denied:401,rate:429}[choice];
      const model='Qwen4-35B-A3B-128K';
      const body=choice==='ok'?{model,choices:[{index:0,message:{role:'assistant',content:'classroom'},finish_reason:'stop'}]}:
        choice==='bad'?{choices:[{message:{label:'classroom'}}]}:{error:{message:choice==='denied'?'Access denied':'Rate limit reached'}};
      add('Ticket','edit',t,'Only fictional text belongs in this demonstration.');
      const response=add('Ask model','http',{statusCode,body},'The HTTP status describes the request. The body contains the saved reply. This preview shows the ticket and the JSON the node would send.',{ticket:t,request:{model,reasoning_effort:'low',max_tokens:1024,temperature:0,messages:[{role:'system',content:'Return exactly one label: classroom, support or other.'},{role:'user',content:t.text}]}});
      if(statusCode!==200)return end('HTTP '+statusCode,statusCode===401?'Check credential access in the editor. Never paste a key here.':'Pause before trying later. Repeating immediately can make this worse.','',true);
      const category=body.choices[0].message.content;
      add('Read category','edit',{id:t.id,statusCode,category:category??null},'Start with body, then choices. Index 0 means the first choice. Read message and then content.',response);
      return category?end('HTTP 200 · classroom','The message has a readable content field. The next lab checks the value itself.'):
        end('HTTP 200 · Missing content','The reply has a label field instead of content. Route this for review.','',true);
    }
    if(lab===8){
      const baseline=value('rule')==='priority';
      s.id='6 rows';
      s.label=field('rule').selectedOptions[0].text;
      const rows=batch.map(t=>{
        const actual=value('rule')==='starter'&&t.category==='support'?'Review':classify({...t,urgent:value('rule')!=='wrong'&&t.urgent});
        return {...t,queue:actual};
      });
      const errors=rows.filter(t=>t.queue!==t.expected).map(t=>({id:t.id,expected:t.expected,actual:t.queue}));
      const score={total:rows.length,correct:rows.length-errors.length,reviews:rows.filter(t=>t.queue==='Review').length,
        failures:rows.filter(t=>t.status==='failure').length,duplicates:rows.filter(t=>t.status==='duplicate').length,sends:rows.filter(t=>t.status==='sent').length,errors};
      add('Batch','book',batch,'The six recorded rows are fixed. The repeated ID is deliberate.');
      add('Assign queue','edit',rows,'For each row, compare the queue chosen by the rule with the expected queue.');
      add('Collect rows','edit',{rows},'The six individual results become one list. Delivery outcomes are historical records.');
      add('Score','check',score,'Correct counts routing matches. Reviews count assignments to Review. A blocked duplicate adds no send.');
      s.rows=rows;
      s.score=score;
      return end(score.correct+'/6 routes correct',score.correct===6?'All queues match. Inspect AV-108 to see why correct routing does not guarantee delivery.':value('rule')==='starter'?'Inspect row 2. Does ordinary support need manual review?':'The changed rule misses urgent requests. Look at row 1 and compare the two queues.','',!baseline);
    }

    let t=ticket();
    s.id=t.id;
    s.label=lab===9?caseLabels[value('case')]:lab===7?faults[value('fault')]:t.id;
    function summary(result){
      if(lab===7||lab===9){
        add('Summary','check',{id:s.id,queue:s.queue,status:result,attempt:s.attempts},
          'The attempt field is zero if the ticket never reached the outbox. A duplicate keeps the earlier attempt count.');
      }
    }
    function hold(node,reason,message){
      s.queue='Review';
      add(node,'approve',{...last,queue:s.queue,status:reason},message);
      summary(reason);
      return end('Staff review · '+node,message,reason,true);
    }
    let doc={...core(t),urgent:t.urgent,category:t.category};
    if(lab===5){
      doc.category=value('category');
      s.label=doc.category;
      add('Ticket','edit',doc,'This test changes one classification while keeping the request fixed. Read the text before trusting a category.');
    }else if(lab===9){
      const raw={...core(t),urgent:t.urgent,fault:t.fault};
      add('Intake','http',raw,'A local event supplies the ticket. No real form is submitted.');
      const clean=add('Normalize','edit',{...raw,id:(raw.id??'').trim(),text:(raw.text??'').trim()},'Remove spaces at the start and end of id and text. The example fields already have no extra spaces, so these values stay the same.');
      t={...t,...clean};
      s.id=t.id;
      add('Has ID?','branch',clean,clean.id?'True. A nonempty ID can continue.':'False. An empty ID must stop for correction.');
      if(!clean.id)return hold('Missing ID','missing-id','The ticket cannot be tracked without an ID. No draft was made.');
      add('Urgent?','branch',clean,clean.urgent?'True. Use the classroom rule before any model check.':'False. Inspect a saved model prediction.');
      if(clean.urgent){
        doc=add('Urgent','edit',{...clean,category:'classroom',queue:'Urgent'},'The urgent branch supplies the classroom category directly.');
      }else{
        add('Classify','http',t,'The simulated receiver returns a saved label and confidence.');
        add('Valid?','branch',t,'Require a recognized category and confidence between 0.80 and 1.');
        if(!isValid(t))return hold('Review','invalid-prediction',t.confidence<.8?'The confidence is too low. No draft was made.':'The proposed label is unknown. No draft was made.');
        doc=add('Support','edit',{...t,queue:'Support'},'A valid prediction can continue to lookup. It still needs supporting advice.');
      }
      doc=add('For lookup','edit',{...doc,status:'ready'},'Both eligible routes now carry a category for lookup.');
    }else{
      doc={...doc,queue:'Urgent',fault:t.fault};
    }
    s.queue=doc.queue||'';
    const article=getPolicy(doc);
    if(lab===5||lab===9){
      add('Handbook','book',handbook,'The second input brings two handbook rows. The match uses category, not the ticket ID.');
      const match=add('Match policy','branch',{...doc,...article},'Merge keeps the original ticket even if no article matches.',
        {ticket:doc,handbook});
      add('Policy found?','branch',match,'Check that policy and advice both exist.');
      if(!article)return hold('Missing policy','missing-policy','No article matches this category. A person needs to check it. No advice was invented.');
    }
    const draft=policyDraft(doc,article);
    add('Draft','edit',lab===6||lab===7?draft:{...last,...draft},'The draft pairs a source code with its exact advice. A person still needs to check the match.');
    if(lab===5){
      return end('Draft · '+article.policy,draft.draft+(doc.category==='support'?' This is printer advice. Would it help someone with a dark projector?':' This is a preview only.'));
    }
    if(!ledger.has(s.id))ledger.set(s.id,{...policyDraft({...t,queue:s.queue},article),decision:'pending'});
    const saved={...ledger.get(s.id)};
    add('Review desk','http',saved,'The first run creates a pending draft. Later runs read the stored decision for this ID.');
    const approved=saved.decision==='approve';
    add('Approved?','branch',saved,approved?'True. The stored decision is approve.':'False. Only the exact decision approve allows delivery.');
    if(!approved){
      const pending=saved.decision==='pending';
      add('Hold','edit',{...saved,status:saved.decision},pending?'Wait for a person to decide.':'Rejected drafts do not reach the outbox.');
      summary(saved.decision);
      return end(pending?'Pending · '+s.id:'Rejected · '+s.id,pending?
        'The draft is waiting. Another run without a decision will leave it pending. Follow this step’s instructions for when to approve or reject.':
        s.id+' was rejected. It added zero replies.',saved.decision,!pending);
    }
    const failedBefore=history.some(x=>x.id===s.id&&x.outcome==='failure');
    function attempt(k){
      const already=outbox.has(s.id);
      const fault=t.fault;
      const retry=!already&&!failedBefore&&k===1&&fault!=='none';
      const status=already?'duplicate':retry?'retry':fault==='persistent'?'failure':'sent';
      const httpStatus=already||status==='sent'?200:fault==='rate'?429:fault==='persistent'?503:0;
      const count=already?outbox.get(s.id).attempt:failedBefore?2:k;
      const explanation=already?'The receiver found this ID in the outbox. Output shows the earlier delivery’s attempt number. This run added no reply.':failedBefore?'This ID already used both attempts. Output shows the earlier count. No new delivery was attempted.':
        status==='sent'?'One entry was added to the local practice outbox.':
        status==='failure'?'The second attempt also failed. No more retries are allowed.':
        httpStatus===0?'The reason is timeout. No HTTP response arrived, so this exercise uses 0 for httpStatus. The workflow sets status to retry to allow one more try.':httpStatus===429?
        'A simulated 429 asks the caller to slow down. The practice service marks this retryable.':'A simulated 503 indicates temporary unavailability.';
      if(status==='sent')outbox.set(s.id,{id:s.id,draft:draft.draft,attempt:count});
      s.attempts=count;
      const reason=already?'already recorded':status==='sent'?'training outbox only':fault;
      // Input is the item that arrived. The request expression sets attempt on a copy.
      const mapping=k===2?
        'Input matches Retry? → Output. It still says attempt 1. The request copies those fields and changes attempt to 2. ':
        'The request copies the input and adds attempt 1. ';
      return add(lab===6?'Training outbox':'Attempt '+k,'http',{...saved,status,attempt:count,httpStatus,reason},mapping+explanation);
    }
    let result=attempt(1);
    if(lab!==6){
      const again=result.status==='retry';
      add('Retry?','branch',result,again?'True. The status is retry. The workflow runs Attempt 2 once, then continues to Summary.':'False. Only status retry opens Attempt 2. This path goes straight to Summary.');
      if(again)result=attempt(2);
      summary(result.status);
    }
    return result.status==='duplicate'?end('Duplicate blocked','This ID already has a reply. The outbox did not grow.','duplicate',true):
      result.status==='failure'?end('Delivery stopped',failedBefore?'Both attempts failed in an earlier run. No new delivery attempt was made. Ask staff to follow up.':'Both attempts failed. Ask staff to follow up.','failure',true):
      end('Recorded · '+s.id,s.attempts===2?'The retry succeeded. Both attempts used the same ID.':'One simulated reply was recorded. No message left this page.','sent');
  }

  const forks={
    'Has ID?':['Ready','Missing ID'],
    'Urgent?':['Urgent','Route'],
    'Route':['Support','Review'],
    'Valid?':['Accepted','Review'],
    'Policy found?':['Draft','Missing policy'],
    'Approved?':['Training outbox','Hold'],
    'Retry?':['Attempt 2','Summary']
  };
  if(lab===4)forks['Urgent?'][1]='Valid?';
  if(lab===9){
    forks['Has ID?'][0]='Urgent?';
    forks['Urgent?'][1]='Classify';
    forks['Valid?'][0]='Support';
  }
  if(lab===7||lab===9)forks['Approved?'][0]='Attempt 1';
  const preview=[
    'Start → Ticket','Form or CSV row → Normalize → Ready or Missing ID','Ticket → Urgent? → Urgent or Route',
    'Ticket → Ask model → Read category','Prediction → Urgent? → Urgent or Valid?',
    'Ticket + Handbook → Match policy → Draft or Missing policy','Draft → Review desk → Approved? → Training outbox or Hold',
    'Draft → Review desk → Approved? → Hold or Attempt 1. After Attempt 1, Retry? leads to Attempt 2 or straight to Summary.','Batch → Assign queue → Collect rows → Score',
    'Intake → routing → handbook lookup → review → Summary. Only an approved draft can reach the training outbox.'
  ];
  const typeNames={
    start:'Manual Trigger',branch:'IF',edit:'Edit Fields',http:'HTTP Request',book:'HTTP Request',approve:'Edit Fields',check:'Edit Fields'
  };
  const nodeTypes={'Route':'Switch','Collect rows':'Aggregate','Both arrivals':'Merge','Match policy':'Merge','Score':'HTTP Request'};
  function diagram(s){
    return '<div class="sm-panel"><h3>Run '+s.number+' · Node diagram</h3>'+
      '<p class="sm-note">Follow the numbers in order. Select a node to inspect this run. '+(s.nodes.some(x=>forks[x.name])?'Dashed labels mark the path skipped at each decision.':'')+'</p>'+
      '<div class="sm-flow">'+s.nodes.map((node,index)=>{
        const next=s.nodes[index+1];
        const fork=forks[node.name],selected=next?.name;
        const taken=fork&&fork.includes(selected);
        const result=taken&&node.name!=='Route'?(fork[0]===selected?'true':'false'):'';
        const unused=taken&&fork.find(name=>name!==selected);
        const skipped=unused==='Summary'?'direct path to Summary':unused;
        return '<div class="sm-path"><button type="button" class="sm-node" data-node="'+index+'" aria-pressed="'+(inspected===index)+'">'+
          '<span class="sm-no">'+(index+1)+'</span>'+icon(node.type)+'<span>'+html(node.name)+'</span></button>'+
          (taken?'<span class="sm-active">'+result+' → '+html(selected)+'</span><span class="sm-inactive">Skipped · '+html(skipped)+'</span>':'')+'</div>';
      }).join('')+'</div></div>';
  }
  function inspector(s){
    const {name,type,reason,input,output}=s.nodes[inspected];
    let incoming=input, outgoing=output;
    let annotation='';
    if(lab===8){
      const i=Number(value('row'));
      if(name==='Batch')outgoing=batch[i];
      if(name==='Assign queue'){incoming=batch[i];outgoing=s.rows[i];}
      if(name==='Collect rows'||name==='Score')incoming={row:i+1,selected:s.rows[i]};
      const preview=name==='Collect rows'?'Input previews one row. Output keeps all six fields on each of the six rows.':
        name==='Score'?'Input previews one row. Score uses all six. To see the full list, select Collect rows and read Output.':
        'The score always includes all six rows.';
      annotation='<p class="sm-note">Run '+s.number+' · '+html(s.label)+' · Row '+(i+1)+' · '+batch[i].id+'. '+preview+'</p>';
    }
    if(name==='Review desk'&&output.decision==='pending'&&ledger.get(output.id)?.decision!=='pending'){
      annotation='<p class="sm-note">This run saw pending. The saved decision for '+html(output.id)+' is now '+html(ledger.get(output.id).decision)+'.</p>';
    }
    const old=selected!==history.length-1;
    const context='<div class="sm-line sm-context"><strong>Run '+s.number+' · '+html(lab===8?s.label:s.id||'No ID')+
      (old?' · Earlier result':'')+'</strong>'+(old?action('latest','Show latest run'):'')+'</div>';
    return '<div class="sm-panel sm-inspect" tabindex="-1">'+context+'<p class="sim-tag">'+html(nodeTypes[name]||typeNames[type])+'</p><h3>'+html(name)+'</h3><p>'+html(reason)+'</p>'+annotation+
      '<div class="sm-grid"><div><h4>Input</h4>'+(incoming===null?'<p>No incoming item. You chose Run.</p>':renderJSON(incoming))+
      '</div><div><h4>Output</h4>'+renderJSON(outgoing)+'</div></div></div>';
  }
  function reviewPanel(){
    if(!hasReview)return '';
    const id=ticket().id;
    const draft=ledger.get(id);
    const blocked=history.some(s=>s.id===id&&['invalid-prediction','missing-id','missing-policy'].includes(s.outcome));
    const note=draft?.decision==='pending'?'Your first decision is final for this draft.':
      draft?'This decision is final. The buttons cannot change it.':
      blocked?'This ticket stopped before review. There is no draft to approve or reject.':
      'No draft for this selection. Run a valid ticket before deciding.';
    const detail=draft?'<p>'+html(draft.text)+'</p><p class="sm-quote">'+html(draft.draft)+'</p><p>Stored decision · <strong>'+draft.decision+'</strong></p>':'';
    return '<div class="sm-panel"><h3>Review desk · '+html(id||'No ID')+'</h3>'+detail+
      '<p class="sm-note">'+note+'</p>'+
      '<div class="sm-actions">'+action('approve','Approve')+action('reject','Reject')+'</div></div>'+
      '<div class="sm-panel"><h3>Training outbox · '+outbox.size+'</h3>'+
      (outbox.size?Array.from(outbox.values(),d=>'<p>'+html(d.id)+' · '+html(d.draft)+'</p>').join(''):'<p>Empty. No replies recorded.</p>')+'</div>';
  }
  function scorePanel(s){
    const r=s.rows[Number(value('row'))];
    return '<div class="sm-panel"><h3>Scorecard · '+html(s.label)+'</h3><div class="sm-score">'+
      Object.entries(s.score).filter(([key])=>key!=='errors').map(([key,v])=>'<div><strong>'+v+'</strong><span>'+key+'</span></div>').join('')+
      '</div><p class="sm-quote"><strong>Row '+(Number(value('row'))+1)+' · '+r.id+'</strong><br>Expected '+r.expected+' · Actual '+r.queue+' · Delivery '+r.status+'</p>'+
      '<p>'+ (r.status==='failure'?'The receiver could not deliver this item. A correct route does not guarantee a send.':r.status==='duplicate'?'The receiver already recorded this ID. No second reply was sent.':r.queue!==r.expected?'The recorded and calculated queues differ. Inspect Assign queue.':'The queue matches the expected destination.')+'</p></div>';
  }
  function makeReport(){
    const count=k=>history.filter(s=>s.outcome===k).length;
    // Use the snapshots from each run. A later approval must never change
    // the decision that an earlier execution actually read.
    const rows=history.map((s,index)=>{
      const read=name=>s.nodes.find(node=>node.name===name)?.output;
      const draft=read('Draft'),decision=read('Review desk')?.decision;
      const before=history[index-1]?.outbox??0;
      const attempts=s.nodes.filter(node=>node.name==='Attempt 1'||node.name==='Attempt 2')
        .map(({name,output:r})=>name+' · '+r.status+' · '+(r.httpStatus===0?'timeout (marker 0)':'HTTP '+r.httpStatus));
      const replay=s.outcome==='duplicate'||(s.outcome==='failure'&&attempts.length===1&&s.attempts===2);
      return [
        'Run '+s.number+' · '+s.label+' · '+(s.id||'no ID'),
        'Queue '+s.queue+' | Decision '+(decision||'none')+' | Result '+s.outcome,
        'Draft '+(draft?.draft||'none')+' | Outbox '+before+' → '+s.outbox+' (+'+(s.outbox-before)+')',
        replay?'No new delivery attempt. Earlier attempt count · '+s.attempts:
          attempts.length?attempts.join(' → '):'No delivery attempt'
      ].join('\n');
    });
    const stats=['Local simulation · No external deliveries',
      'Total runs '+history.length+' · Recorded '+outbox.size+' · Duplicate attempts blocked '+count('duplicate'),
      'Rejected IDs '+Array.from(ledger.values()).filter(r=>r.decision==='reject').length+' · Pending IDs '+Array.from(ledger.values()).filter(r=>r.decision==='pending').length,
      'Failed runs '+count('failure')+' · Flagged runs '+(count('invalid-prediction')+count('missing-id')+count('missing-policy')),
      '',rows.join('\n\n')
    ];
    return stats.join('\n');
  }
  function reportPanel(){
    const saw=(id,outcome)=>history.some(run=>run.id===id&&run.outcome===outcome);
    const tests=[
      ['Urgent projector approved and recorded',saw('AV-101','sent')],
      ['Repeated AV-101 blocked',saw('AV-101','duplicate')],
      ['Ordinary support rejected',saw('IT-102','reject')],
      ['Missing ID stopped',saw('','missing-id')],
      ['Bad prediction flagged',saw('IT-104','invalid-prediction')],
      ['Missing policy flagged',saw('EX-105','missing-policy')],
      ['Recovered from Rate limit once (AV-106)',saw('AV-106','sent')],
      ['Persistent failure stopped',saw('AV-108','failure')]
    ];
    const count=tests.filter(([,done])=>done).length;
    const checklist='<details><summary>Step 7 evidence · '+count+' of 8 cases demonstrated</summary>'+
      '<p>Step 7 calls for 12 runs. This shift has '+history.length+'. Use Rate limit once (AV-106) for the recovery check. Save the report before trying Timeout once (AV-107) separately.</p><ul>'+
      tests.map(([name,done])=>'<li><strong>'+(done?'Done':'Still needed')+'</strong> · '+name+'</li>').join('')+'</ul></details>';
    return '<div class="sm-panel"><h3>Shift report</h3><p>Each run shows the decision it read, any cited draft, each delivery attempt and the change in the outbox. Copy the report before resetting. Add your expected queues and verdicts in your notes.</p>'+checklist+
      '<textarea aria-label="Shift report" readonly>'+html(makeReport())+'</textarea><div class="sm-actions">'+action('copy','Copy report')+
      '<span role="status"></span></div></div>';
  }
  function outcome(title,body,warning=false){
    return '<div class="sm-result'+(warning?' sm-warn':'')+'"><h3>'+html(title)+'</h3><p>'+html(body)+'</p></div>';
  }
  function currentRun(s){
    const old=selected!==history.length-1;
    const description=lab===8?s.label+' · 6 rows':s.id||'No ID';
    return '<div class="sm-panel sm-bar"><h3>Run '+s.number+' · '+html(description)+'</h3>'+
      (old?'<p>This is an earlier result. Run uses the current settings above.</p>':'')+
      (hasReview?'<p>Outbox after this run · '+s.outbox+'</p>':'')+'</div>';
  }
  function historyPanel(){
    return '<div class="sm-panel"><h3>Execution history</h3><p class="sm-note">Newest first. Open a run to inspect its saved inputs and outputs.</p><div class="sm-log">'+
      history.slice().reverse().map((s,i)=>'<button type="button" data-run="'+(history.length-1-i)+'" aria-pressed="'+(history.length-1-i===selected)+'">'+
        '<span>Run '+s.number+' · '+html(s.id||'No ID')+'</span><span>'+html(s.label)+' · '+html(s.name)+(hasReview?' · Outbox '+s.outbox:'')+'</span></button>').join('')+'</div></div>';
  }
  function resultHelp(s,current){
    if(!s)return 'Choose Run to activate the diagram. Select a numbered node to see its input and output.';
    if(!hasReview)return s.explain;
    if(!current){
      const past=s.outcome==='pending'?'This draft was pending when the run finished. ':'You are reading a saved run. ';
      return past+'Choose Show latest run to see the current decision panel and outbox.'+
        (ticket().id===s.id?'':(' To review this case, select '+s.label+' in '+(lab===7?'Delivery test':'Ticket case')+'.'));
    }
    if(ticket().id!==s.id)return 'This diagram shows the last run. The controls above are set to a different case.';
    if(s.outcome==='pending'&&ledger.get(s.id).decision!=='pending'){
      return 'This run saw pending. The saved decision is now '+ledger.get(s.id).decision+'. The next run will act on that decision.';
    }
    if(lab===9&&root.closest('[data-page]')?.dataset.page==='7'){
      if((s.outcome==='sent'||s.outcome==='duplicate')&&s.id==='IT-102')return s.explain+' Step 7 asks you to reject IT-102. Save any evidence you need, then reset and repeat Step 7. A saved decision cannot be changed.';
      if(s.outcome!=='reject')return s.explain;
      if(['AV-101','AV-106','AV-108'].includes(s.id))return s.explain+' This shift needs an approval for '+s.id+'. Save any evidence you need, then reset and repeat Step 7. A saved decision cannot be changed.';
      const next=!history.some(r=>r.outcome==='missing-id')?' Under Ticket case, choose Missing ID and click Run.':'';
      return s.explain+' Keep this shift open.'+next+' Save the report before using Reset. Reset clears every case in the shift.';
    }
    return s.explain;
  }
  function update(title='',message='',warning=false){
    const s=history[selected];
    const current=selected===history.length-1;
    const heading=title||(s?'Run '+s.number+' · '+s.name:'Ready to run');
    let help=message||resultHelp(s,current);
    if(lab===8&&s){
      const rule=field('rule').selectedOptions[0].text;
      if(rule!==history[history.length-1].label){
        help='Choose Run to apply '+rule+'. The visible score is from Run '+s.number+' using '+s.label+'.';
        warning=true;
      }else if(rule!==s.label){
        help='This saved score uses '+s.label+'. The Queue rule menu sets the next run.';
      }
    }
    if(lab===7||lab===9){
      const target=lab===7?field('fault'):field('case');
      root.querySelector('.sm-hint').textContent='Run uses '+target.selectedOptions[0].text+' · '+(ticket().id||'No ID');
    }
    display.innerHTML=outcome(heading,help,warning||(!title&&s?.warning))+
      (current?reviewPanel():'')+(s?
      currentRun(s)+(lab===8?scorePanel(s):'')+diagram(s)+inspector(s)+(lab===9?reportPanel():'')+historyPanel():
      '<div class="sm-panel sm-preview"><h3>Preview</h3><p>'+html(preview[lab])+'</p></div>');
    status.textContent=heading+'. '+help;
  }
  function reset(){
    history=[];ledger=new Map();outbox=new Map();selected=-1;inspected=0;
    const inputs=fields();
    root.setAttribute('aria-labelledby','sim-heading');
    root.innerHTML='<div class="sim-head"><div><p class="sim-tag">Offline simulation · n8n</p><h2 id="sim-heading">'+names[lab]+'</h2></div>'+action('reset','Reset')+'</div>'+
      '<p>'+intro[lab]+'</p><p class="sm-note">Use fictional data only. No network calls. Your runs carry over between steps in this tab. Save your notes before Reset or reload clears the history.</p>'+
      (inputs?'<div class="sm-controls">'+inputs+'</div>':'')+
      '<div class="sm-actions">'+action('run','Run','primary')+'<span class="sm-hint" id="sm-run-hint">Manual start · '+(hasReview?'Training outbox only':'No deliveries')+'</span></div>'+
      '<p class="sm-sr" role="status" aria-atomic="true"></p><div class="sm-output"></div>';
    root.querySelector('[data-action=run]').setAttribute('aria-describedby','sm-run-hint');
    display=root.querySelector('.sm-output');
    status=root.querySelector('.sm-sr');
    update();
  }
  function inspect(i){
    inspected=i;
    root.querySelectorAll('[data-node]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.node===i)));
    const prev=display.querySelector('.sm-inspect');
    prev.outerHTML=inspector(history[selected]);
    const next=display.querySelector('.sm-inspect');
    status.textContent='Inspecting '+history[selected].nodes[i].name+'. '+history[selected].nodes[i].reason;
    if(next.getBoundingClientRect().top>innerHeight-145){
      next.scrollIntoView({block:'nearest'});
    }
  }
  function chooseRun(index){
    const previous=history[selected];
    const active=previous?.nodes[inspected].name;
    selected=index;
    const s=history[index];
    const previousNode=s.nodes.findIndex(node=>node.name===active);
    inspected=previousNode>=0?previousNode:s.nodes.length-1;
    update();
    const view=display.querySelector('.sm-inspect');
    view.focus({preventScroll:true});
    view.scrollIntoView({block:'nearest'});
  }
  root.addEventListener('input',ev=>{
    if(ev.target.matches('input[type=text]')){
      display.querySelector('.sm-result').outerHTML=outcome('Edits ready','Choose Run to use the edited values. Previous results stay unchanged.');
    }
  });
  root.addEventListener('change',ev=>{
    const key=ev.target.dataset.field;
    if(!key||ev.target.type==='text')return;
    if(key==='row'&&history.length){
      update('Inspecting row '+(Number(value('row'))+1),'The selected row changes the preview. The score still uses all six rows.');
      return;
    }
    selected=history.length-1;
    if(selected>=0)inspected=history[selected].nodes.length-1;
    const previewTicket=lab===9||lab===7?ticket():null;
    update(previewTicket?(previewTicket.id||'No ID')+' · '+previewTicket.text:'Settings changed',
      history.length?'Choose Run to apply these settings. The diagram below still shows your last run.':'Choose Run to try these settings.');
  });
  root.addEventListener('click',async ev=>{
    const button=ev.target.closest('button');
    if(!button || !root.contains(button))return;
    if(button.dataset.node!==undefined){inspect(+button.dataset.node);return;}
    if(button.dataset.run!==undefined){chooseRun(+button.dataset.run);return;}
    const action=button.dataset.action;
    if(action==='reset'){
      reset();root.querySelector('[data-action=reset]').focus({preventScroll:true});
      status.textContent='Activity reset. Ready to run.';
    }else if(action==='run'){
      const s=simulation();
      history.push(s);
      selected=history.length-1;
      inspected=s.nodes.length-1;
      update();
    }else if(action==='approve'||action==='reject'){
      const draft=ledger.get(ticket().id);
      if(!draft){
        const stopped=history.some(s=>s.id===ticket().id);
        update('No pending draft',stopped?'This ticket stopped before review. Inspect Summary to see why.':'Run a valid ticket first.',true);
      }else if(draft.decision!=='pending'){
        const effect=draft.decision==='reject'?'A rejected draft stays on hold.':
          outbox.has(draft.id)?'The outbox already contains this reply.':
          history.some(s=>s.id===draft.id&&s.outcome==='failure')?'This ticket has used both delivery attempts.':
          'Run will act on that approval and may record a reply.';
        const recovery=action!==draft.decision?' To start over, save your notes first. Reset clears all cases.':'';
        update('No pending draft',draft.id+' already has a final decision of '+draft.decision+'. '+effect+recovery,true);
      }else{
        draft.decision=action;
        update(action==='approve'?'Approval saved':'Rejection saved','Choose Run again with the same ticket. The outbox has not changed yet.');
      }
      root.querySelector('[data-action="'+action+'"]').focus({preventScroll:true});
    }else if(action==='latest'){
      chooseRun(history.length-1);
    }else if(action==='copy'){
      const report=display.querySelector('textarea');
      const result=button.nextElementSibling;
      try{
        await navigator.clipboard.writeText(report.value);
        result.textContent='Copied.';
      }catch{
        report.focus();report.select();
        result.textContent='Selected. Copy with Ctrl+C or ⌘C, or use Copy on your device.';
      }
    }
  });
  reset();
})();
