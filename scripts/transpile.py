#!/usr/bin/env python3
"""
dictum-transpile — run Dictum transpiler + validator from inside the skill.

Usage (called by Claude via bash_tool):
  python scripts/transpile.py <source_or_file> [--backend c|cpp] [--stdlib] [--cpp-std 20] [--validate-only] [--summary]

Input:  path to .dict file  OR  raw Dictum source text on stdin
Output: JSON to stdout with keys: ok, code, warnings, errors, stdlib_headers, summary

Claude reads the JSON and presents code / errors to the user.
"""

import sys
import os
import json
import argparse

# Engine is at ../engine relative to this script
ENGINE_DIR = os.path.join(os.path.dirname(__file__), '..', 'engine')
sys.path.insert(0, ENGINE_DIR)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('source', nargs='?', help='.dict file path or "-" for stdin')
    p.add_argument('--backend', choices=['c','cpp'], default='c')
    p.add_argument('--stdlib', action='store_true')
    p.add_argument('--cpp-std', type=int, default=20)
    p.add_argument('--validate-only', action='store_true')
    p.add_argument('--summary', action='store_true')
    p.add_argument('--grammar', action='store_true')
    args = p.parse_args()

    # Read source
    if args.source and args.source != '-':
        if not os.path.exists(args.source):
            print(json.dumps({'ok': False, 'errors': [f'File not found: {args.source}']}))
            return 1
        with open(args.source, encoding='utf-8') as f:
            source = f.read()
        source_path = args.source
    else:
        source = sys.stdin.read()
        source_path = ''

    from dictumc.transpiler import Transpiler, StdlibTranspiler
    from dictumc.validator import ValidationError

    TranspilerClass = StdlibTranspiler if args.stdlib else Transpiler

    try:
        t = TranspilerClass(
            source=source,
            backend=args.backend,
            cpp_standard=args.cpp_std,
            source_path=source_path,
        )
        result = t.run(
            validate=True,
            summary=args.summary,
            grammar_guided=args.grammar,
        )
    except SyntaxError as e:
        print(json.dumps({'ok': False, 'errors': [f'SyntaxError: {e}']}))
        return 1
    except ValidationError as e:
        print(json.dumps({'ok': False, 'errors': [f'ValidationError: {e}']}))
        return 1
    except Exception as e:
        print(json.dumps({'ok': False, 'errors': [f'InternalError: {e}']}))
        return 1

    out = {
        'ok': True,
        'code': result['code'] if not args.validate_only else '',
        'warnings': result.get('warnings', []),
        'errors': [],
        'stdlib_headers': result.get('stdlib_headers', []),
        'summary': result.get('summary', ''),
        'h_code': result.get('h_code', ''),
        'hpp_code': result.get('hpp_code', ''),
        'makefile': result.get('makefile', ''),
    }
    print(json.dumps(out))
    return 0

if __name__ == '__main__':
    sys.exit(main())
