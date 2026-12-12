"""Run one SIU AI Gateway lab from a checkout. No third-party packages required."""
import argparse
import importlib
import json
from pathlib import Path
import sys
import unittest

from gateway import Gateway, GatewayError, read_key

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lab', type=int, choices=range(1, 15), help='Lab number, e.g. 03')
    parser.add_argument('--live', action='store_true', help='Send requests to SIU with your own key')
    parser.add_argument('--text', help='Replace the sample input')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--web', action='store_true', help='Run a local browser interface')
    modes.add_argument('--test', action='store_true', help='Run offline tests only')
    args = parser.parse_args()
    number = f'{args.lab:02d}'
    dirs = list(ROOT.glob(number + '-*'))
    if len(dirs) != 1 or not (dirs[0] / 'lab.py').is_file():
        parser.error('Lab folder missing. Download the whole API/labs directory.')
    sys.path.insert(0, str(dirs[0]))
    lab = importlib.import_module('lab')
    if args.test:
        if args.live or args.text:
            parser.error('--test uses built-in offline fixtures. Run separately from --live or --text.')
        suite = unittest.defaultTestLoader.discover(str(dirs[0]), 'test*.py')
        if not suite.countTestCases():
            parser.error('No tests were found.')
        return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
    api = Gateway(read_key()) if args.live else None
    text = lab.DEFAULT if args.text is None else args.text
    if args.web:
        from labweb import serve
        serve(lab, api, number, text)
        return 0
    result = lab.run(api, text)
    report = {'lab': number, 'title': lab.TITLE, 'mode': 'SIU' if api else 'Offline',
              'result': result, 'calls': api.calls if api else []}
    print(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2))
    return 0


if __name__ == '__main__':
    if sys.version_info < (3, 10):
        raise SystemExit('Please use Python 3.10 or newer.')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    try:
        raise SystemExit(main())
    except (ValueError, GatewayError) as exc:
        raise SystemExit(str(exc)) from None
    except KeyboardInterrupt:
        raise SystemExit('Stopped.')
