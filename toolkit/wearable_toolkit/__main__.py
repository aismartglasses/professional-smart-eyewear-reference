# SPDX-License-Identifier: Apache-2.0
"""Run: python -m wearable_toolkit COMMAND INPUT.json"""
import argparse
import json
import sys
from pathlib import Path
from . import __version__, battery, bom, latency, sdk_gate
MODELS = dict(battery=battery, bom=bom, latency=latency, sdk=sdk_gate)


def no_duplicates(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f'invalid JSON numeric constant: {value}')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', action='version', version=__version__)
    parser.add_argument('command', choices=MODELS)
    parser.add_argument('input', type=Path)
    parser.add_argument('--require-pass', action='store_true', help='SDK/latency: exit 3 for non-pass gate')
    args = parser.parse_args(argv)
    if args.require_pass and args.command not in ('sdk','latency'):
        parser.error('--require-pass applies only to sdk and latency')
    try:
        with args.input.open(encoding='utf-8') as source:
            data = json.load(source, object_pairs_hook=no_duplicates, parse_constant=reject_constant)
        report = MODELS[args.command](data)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError, RecursionError) as error:
        print(f'Invalid input: {error}', file=sys.stderr)
        return 2
    return 3 if args.require_pass and report['gate']!='pass' else 0


if __name__ == '__main__':
    raise SystemExit(main())
