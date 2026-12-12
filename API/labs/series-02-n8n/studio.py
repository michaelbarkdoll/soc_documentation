"""Start a private n8n lab profile. Only imports into a new profile on request."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from desk import HOME, ROOT

PIN = '2.50.9'
TARGET = HOME / 'tools'
NODE = '24.15.0'
LABS = {d.name[:2]: d for d in sorted(ROOT.glob('[0-9][0-9]-*')) if d.is_dir()}


def environment(folder, port=5678, broker=5679):
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(
        ('N8N_', 'SIU_', 'S02_', 'DB_', 'EXECUTIONS_', 'QUEUE_', 'CREDENTIALS_', 'WEBHOOK_URL'))}
    env.update(N8N_USER_FOLDER=str(Path(folder).resolve()),
               N8N_HOST='127.0.0.1', N8N_PORT=str(port), N8N_LISTEN_ADDRESS='127.0.0.1',
               N8N_RUNNERS_BROKER_PORT=str(broker), N8N_RUNNERS_BROKER_LISTEN_ADDRESS='127.0.0.1',
               N8N_DIAGNOSTICS_ENABLED='false', N8N_VERSION_NOTIFICATIONS_ENABLED='false',
               N8N_TEMPLATES_ENABLED='false', N8N_PERSONALIZATION_ENABLED='false',
               N8N_COMMUNITY_PACKAGES_ENABLED='false', N8N_HIRING_BANNER_ENABLED='false',
               N8N_LOG_LEVEL='info',
               N8N_BLOCK_ENV_ACCESS_IN_NODE='true', GENERIC_TIMEZONE='America/Chicago',
               EXECUTIONS_DATA_PRUNE='true', EXECUTIONS_DATA_MAX_AGE='24',
               N8N_EDITOR_BASE_URL=f'http://127.0.0.1:{port}/',
               WEBHOOK_URL=f'http://127.0.0.1:{port}/')
    if os.name != 'nt':
        env['N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS'] = 'true'
    return env


def executable():
    node = shutil.which('node')
    if not node:
        raise SystemExit('Install Node.js '+NODE+' first. See SETUP.md.')
    override = os.getenv('S02_N8N_BIN')
    program = Path(override).resolve() if override else TARGET / 'node_modules' / 'n8n' / 'bin' / 'n8n'
    if not program.is_file():
        raise SystemExit('Install n8n using studio.py --install first. See SETUP.md.')
    if program.suffix.lower() in ('.cmd', '.ps1'):
        program = program.parent.parent / 'n8n' / 'bin' / 'n8n'
    return [node, str(program)]


def check_runtime(env):
    exe = executable()
    node = subprocess.check_output([exe[0], '--version'], env=env, text=True).strip()
    found = subprocess.check_output(exe + ['--version'], env=env, text=True).strip().splitlines()[-1]
    print(f'Node {node}, n8n {found}, Python {sys.version.split()[0]}', flush=True)
    if found != PIN or not node.startswith('v24.'):
        raise SystemExit(f'Use n8n {PIN} with Node {NODE}. See SETUP.md.')


def import_set(env, workflows, file):
    file.write_text(json.dumps(workflows), encoding='utf8')
    res = subprocess.run(executable()+['import:workflow','--input='+str(file.resolve())],
                         capture_output=True, env=dict(env, N8N_LOG_LEVEL='info'), text=True, encoding='utf8', errors='replace', timeout=300)
    if res.returncode or 'successfully imported' not in res.stdout.lower():
        raise RuntimeError('Import failed. '+(res.stdout+res.stderr)[-1300:])
    print(f'Imported {len(workflows)} inactive workflows.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--install', action='store_true', help='Install the pinned npm version into ~/siu-s02/tools.')
    mode.add_argument('--check', action='store_true', help='Show the installed versions and exit.')
    mode.add_argument('--load', action='store_true', help='Import the series once into an empty profile, then exit.')
    parser.add_argument('--profile', default='practice', help='A new name gives you a separate, blank n8n instance.')
    parser.add_argument('--port', type=int, default=5678)
    args = parser.parse_args()
    if not re.fullmatch('[a-z][a-z0-9-]{0,24}', args.profile) or not 1024 <= args.port <= 65534:
        parser.error('Choose a short lowercase profile name and a port from 1024 to 65534.')
    folder = HOME / 'profiles' / args.profile
    env = environment(folder, args.port, args.port+1)
    if args.install:
        if not shutil.which('node') or not subprocess.check_output(['node', '-v'], text=True).startswith('v24.'):
            raise SystemExit('Install Node.js '+NODE+' first.')
        npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm')
        if not npm:
            raise SystemExit('Install the npm package manager with Node.js.')
        TARGET.mkdir(parents=True, exist_ok=True)
        subprocess.run([npm,'install','--prefix',str(TARGET),'--no-audit','--no-fund','--save-exact','n8n@'+PIN],
                       check=True, env=env)
    check_runtime(env)
    if args.install or args.check:
        return
    if args.load:
        if (folder / '.n8n' / 'database.sqlite').exists():
            raise SystemExit('This profile already has a database. Use Import from File or choose a new --profile.')
        folder.mkdir(parents=True, exist_ok=True)
        workflows = [json.loads((f/name).read_text(encoding='utf8')) for f in LABS.values()
                     for name in ('starter.json','solved.json')]
        if any(w.get('active') is not False or any(n.get('credentials') for n in w['nodes']) for w in workflows):
            raise SystemExit('Only inactive, unbound series files belong here.')
        import_set(env, workflows, folder / 'course.json')
        return
    folder.mkdir(parents=True, exist_ok=True)
    print(f'Open http://127.0.0.1:{args.port}/ once the editor is ready. Stop it here with Ctrl+C.', flush=True)
    try:
        raise SystemExit(subprocess.call(executable()+['start'], env=env))
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
