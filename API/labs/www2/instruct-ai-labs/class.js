'use strict';
(() => {
  const $ = s => document.querySelector(s);
  const all = s => Array.from(document.querySelectorAll(s));
  const endpoint = location.origin === 'null' ? '*' : location.origin;
  if ($('.course')) {
    const sections = all('.guides article'), tabs = all('.contents a');
    const label = document.createElement('label'), picker = document.createElement('select');
    label.className = 'quick';
    label.textContent = 'Choose a scenario';
    for (const tab of tabs) picker.add(new Option(tab.firstElementChild.textContent+' · '+tab.lastChild.textContent,tab.hash));
    picker.addEventListener('change', () => { location.hash = picker.value; });
    label.appendChild(picker);
    $('.contents').before(label);
    function topic(focus) {
      const current = sections.find(el => '#' + el.id === location.hash) || sections[0];
      picker.value = '#'+current.id;
      for (const article of sections) article.hidden = article !== current;
      for (const tab of tabs) {
        if (tab.hash === '#' + current.id) tab.setAttribute('aria-current','page');
        else tab.removeAttribute('aria-current');
      }
      if (focus) {
        current.focus({preventScroll:true});
        (label.offsetWidth ? label : current).scrollIntoView({block:'start'});
        if (matchMedia('(min-width: 55rem)').matches) {
          const active = $('.contents [aria-current]');
          const nav = $('.contents');
          const rect = active.getBoundingClientRect();
          if (rect.top < nav.getBoundingClientRect().top || rect.bottom > nav.getBoundingClientRect().bottom) {
            nav.scrollTop += rect.top - nav.getBoundingClientRect().top - 45;
          }
        }
      }
    }
    topic(false);
    addEventListener('hashchange', () => topic(true));
    $('#print').addEventListener('click', () => window.print());
    let closed = [];
    addEventListener('beforeprint', () => {
      closed = all('article:not([hidden]) details:not([open])');
      for (const detail of closed) detail.open = true;
    });
    addEventListener('afterprint', () => { for (const detail of closed) detail.open = false; });
    $('#print').textContent = 'Print scenario';
    document.body.classList.add('ready');
    return;
  }

  const slides = all('.sheet'), notes = all('.cue'), select = $('#jump');
  if (!slides.length) return;
  const presenter = !!$('#open');
  let i = 0, audience = null, timer;
  const fromHash = () => Math.max(0, slides.findIndex(s => '#' + s.id === location.hash));
  const alertUser = msg => { if ($('#message')) $('#message').textContent = msg; };
  const send = (win, command) => {
    if (!win || win.closed) return;
    win.postMessage({app:'siu-classroom-v1',command,id:slides[i].id},endpoint);
  };
  function monitor() {
    if (audience && audience.closed) {
      clearInterval(timer);
      audience = null;
      $('#open').textContent = 'Open classroom window ↗';
      alertUser('Classroom window closed. Your place is saved in this tab.');
    }
  }
  function show(next,notify=true) {
    if (!Number.isInteger(next) || next < 0 || next >= slides.length) return;
    i = next;
    slides.forEach((slide,k) => { slide.hidden = k !== i; });
    notes.forEach((note,k) => { note.hidden = k !== i; });
    const id = slides[i].id, title = slides[i].querySelector('h2').textContent;
    if (location.hash !== '#' + id) {
      try { history.replaceState(null,'','#'+id); } catch { location.hash=id; }
    }
    $('#guide').href = './#scenario-' + Math.floor(i/4);
    select.selectedIndex = i;
    $('#prev').disabled = i === 0;
    $('#next').disabled = i === slides.length-1;
    $('#position').textContent = 'Slide '+(i+1)+' of '+slides.length+' · '+title;
    if (presenter) {
      $('#alone').href = 'slides.html#'+id;
      $('#nextTitle').textContent = i === slides.length-1 ? 'End of series' :
        (i%4===3 ? 'Scenario '+Math.floor((i+1)/4)+' · ' : '')+slides[i+1].querySelector('h2').textContent;
      $('.notes').scrollTop = 0;
      monitor();
    }
    if (notify) send(presenter ? audience : window.opener,'move');
  }
  if (presenter) {
    $('#open').addEventListener('click', () => {
      monitor();
      if (audience) {
        audience.focus();
        send(audience,'move');
        return;
      }
      audience = window.open('slides.html#'+slides[i].id,'_blank','popup,width=1200,height=780');
      if (!audience) {
        alertUser('The browser blocked the classroom window. Allow pop-ups here and try again, or choose Slides only before sharing.');
        return;
      }
      alertUser('Opening classroom window…');
      timer = setInterval(monitor,1200);
    });
  } else {
    const full = $('#full');
    if (window.opener) {
      $('#guide').textContent = 'Close classroom window';
      $('#guide').addEventListener('click', e => {e.preventDefault();window.close();});
    }
    if (!document.fullscreenEnabled) full.hidden = true;
    full.addEventListener('click',async () => {
      try {
        if (document.fullscreenElement) await document.exitFullscreen();
        else await document.documentElement.requestFullscreen();
      } catch {
        full.textContent = 'Use browser full screen';
      }
    });
    document.addEventListener('fullscreenchange', () => {
      full.textContent = document.fullscreenElement ? 'Exit full screen' : 'Full screen';
      if (document.fullscreenElement) $('#main').focus({preventScroll:true});
    });
  }
  addEventListener('message', e => {
    if (e.origin !== location.origin || !e.source || e.source !== (presenter ? audience : window.opener)) return;
    if (e.data?.app !== 'siu-classroom-v1') return;
    if (presenter && e.data.command === 'ready') {
      send(audience,'move');
      $('#open').textContent = 'Focus classroom window ↗';
      alertUser('Connected. Move the classroom window to the projector. Use ← or → in either window to advance both.');
    } else if (presenter && e.data.command === 'exit') {
      clearInterval(timer); audience = null;
      $('#open').textContent = 'Open classroom window ↗';
      alertUser('Classroom window disconnected. Open it again to resume sharing.');
    } else if (e.data.command === 'move') show(slides.findIndex(s => s.id === e.data.id),false);
  });
  $('#prev').addEventListener('click', () => show(i-1));
  $('#next').addEventListener('click', () => show(i+1));
  select.addEventListener('change', () => show(select.selectedIndex));
  addEventListener('hashchange', () => show(fromHash()));
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.altKey || e.metaKey || e.shiftKey || e.target.closest('select,input,textarea')) return;
    const keys = {ArrowLeft:i-1,ArrowRight:i+1,PageDown:i+1,PageUp:i-1,Home:0,End:slides.length-1};
    if (Object.hasOwn(keys,e.key)) {e.preventDefault(); show(keys[e.key]);}
  });
  show(fromHash(),false);
  document.body.classList.add('ready');
  if (!presenter && window.opener) {
    addEventListener('pageshow', () => send(window.opener,'ready'));
    addEventListener('pagehide', () => send(window.opener,'exit'));
  }
  window.scrollTo(0,0);
})();

