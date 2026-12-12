"""Server-rendered views. All learner and gateway text is escaped."""
from html import escape
from pathlib import Path
from studio import PracticeCoach

STYLES = Path(__file__).with_name('tutor.css').read_text(encoding='utf8')


def e(item):
    return escape(str(item), quote=True)


def evidence(w):
    if not w.rows:
        text = ('Check the highlighted feedback before your next attempt.' if w.message else
                'Run checks to compare six expected counts with your results.')
        return f'''<h2>Test results</h2><p>{text}</p>
        <p class="guidance"><strong>Predict first</strong><br>
        What should the function return for {e(w.exercise.cases[2][0])}? Write your prediction
        before checking the program.</p>'''
    rows = []
    for i, row in enumerate(w.rows):
        label = 'Pass' if row['actual'] == row['expected'] else 'Fail'
        picked = ' class="picked"' if i == w.focus else ''
        rows.append(f'''<tr{picked}><th scope="row">{e(row['values'])}</th>
        <td>{row['expected']}</td><td>{row['actual']}</td>
        <td class="{label.lower()}">{label}</td></tr>''')
    extra = '''<p class="success"><strong>Exercise complete.</strong> Explain your change,
               then select another exercise or design a seventh test.</p>'''
    if w.focus is not None:
        item = w.rows[w.focus]
        trace = ''.join(f'''<tr><th scope="row">{value}</th><td>{before}</td>
                     <td>{taken}</td><td>{after}</td></tr>'''
                        for value, before, taken, after in item['trace'])
        extra = f'''<h3>Trace for {e(item['values'])}</h3>
        <table aria-label="Counter trace"><thead><tr>
        <th scope="col">Input</th><th scope="col">Before</th><th scope="col">Condition</th>
        <th scope="col">After</th></tr></thead><tbody>{trace}</tbody></table>'''
    return f'''<div class="heading"><h2>Test results</h2>
    <strong class="count">{w.passed}/6 passed</strong></div>
    <table aria-label="Six test cases"><thead><tr><th scope="col">Input</th>
    <th scope="col">Expected</th><th scope="col">Actual</th>
    <th scope="col">Result</th></tr></thead><tbody>{''.join(rows)}</tbody></table>{extra}'''


def coach(w, api):
    message = 'Offline hints follow the test results. Your question is saved only in this session.'
    if isinstance(api, PracticeCoach):
        message = 'Local simulation. The first hint tests a made-up number. Ask again for a comparison.'
    elif api is not None:
        message = ('Asking sends your question, selected test evidence and up to two prior '
                   'turns to SIU. Use fictional examples. Omit keys, names and code.')
    transcript = ''
    for turn in reversed(w.turns):
        transcript += f'''<article><p class="meta">{e(turn['source'])} &nbsp; / &nbsp;
        Level {turn['level']} &nbsp; / &nbsp; {e(turn['case'])}</p>
        <p><strong>You</strong> &nbsp; {e(turn['question'])}</p>
        <p><strong>Tutor</strong> &nbsp; {e(turn['hint'])}</p></article>'''
    return f'''<section class="coach"><h2 id="coaching">Tutor conversation</h2>
    <label for="question">Your question</label>
    <div class="ask"><input name="question" id="question" maxlength="220"
       placeholder="What should I check first?">
    <button name="action" value="ask" formnovalidate {'disabled' if not w.rows else ''}>
    Ask for a hint</button></div><p class="help">{message}</p>{transcript}</section>'''


def render(app, task='scores', token=''):
    """Return a complete view for an existing Studio. No network requests."""
    w = app.work[task]
    ex = w.exercise
    complete = sum(item.complete for item in app.work.values())
    mode = ('Local simulation' if isinstance(app.api, PracticeCoach)
            else 'SIU gateway' if app.api else 'Offline')
    version = 'Your build' if app.policy else 'Demo'
    links = []
    for key, item in app.work.items():
        current = ' aria-current="page"' if key == task else ''
        done = ' (done)' if item.complete else ''
        links.append(f'<a href="/?task={key}"{current}>{e(item.exercise.title)}{done}</a>')
    warning = f'<p role="alert" id="warning">{e(w.message)}</p>' if w.message else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(ex.title)} | Build your own AI programming tutor</title>
    <style>{STYLES}</style></head><body>
    <header><div><span>SIU School of Computing &nbsp; / &nbsp; Lab 1A</span>
    <span>{version} &nbsp; / &nbsp; {mode}</span></div></header>
    <main><div class="heading"><h1>Programming tutor</h1>
    <strong class="progress">{complete} of {len(app.work)} complete</strong></div>
    <nav aria-label="Choose an exercise">{''.join(links)}</nav>{warning}
    <form method="post" action="/act" autocomplete="off">
    <input type="hidden" name="token" value="{e(token)}">
    <input type="hidden" name="task" value="{task}">
    <input type="hidden" name="version" value="{w.version}">
    <div class="grid">
    <section class="edit"><h2>{e(ex.title)}</h2><p>{e(ex.rule)}</p>
    <label for="code">Python exercise</label>
    <textarea name="code" id="code" rows="6" spellcheck="false" maxlength="1800"
    aria-describedby="tips">{e(w.program)}</textarea>
    <p class="help" id="tips">Edit the comparison, threshold or amount added. Run checks to
    keep your changes before switching exercises.</p>
    <div class="buttons"><button name="action" value="check">Run checks</button>
    <button class="secondary" name="action" value="reset" formnovalidate>Load starter</button>
    </div></section>
    <section class="results" id="checks" tabindex="-1">{evidence(w)}</section></div>
    {coach(w, app.api)}
    </form><footer>Progress stays in this running session. Stop the server with Ctrl+C in the terminal.</footer>
    </main></body></html>'''
