#!/usr/bin/env python3
"""
dictum-grammar — run grammar-constrained parse and report token-by-token acceptance.

Usage:
  python scripts/grammar_check.py <source_or_file> [--backend c|cpp] [--verbose]

Output JSON:
  { ok: bool, rejected_tokens: [{token, line, state}], accepted: int, total: int }

Use this when you need to know EXACTLY which token the grammar rejected.
"""
import sys, os, json, argparse

ENGINE_DIR = os.path.join(os.path.dirname(__file__), '..', 'engine')
sys.path.insert(0, ENGINE_DIR)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('source', nargs='?')
    p.add_argument('--backend', choices=['c','cpp'], default='c')
    p.add_argument('--verbose', action='store_true')
    args = p.parse_args()

    if args.source and args.source != '-':
        if not os.path.exists(args.source):
            print(json.dumps({'ok': False, 'errors': [f'File not found: {args.source}']}))
            return 1
        with open(args.source, encoding='utf-8') as f:
            source = f.read()
    else:
        source = sys.stdin.read()

    from dictumc.lexer import Lexer, TokenType
    from dictumc.grammar import DictumGrammar

    lexer = Lexer(source)
    tokens = lexer.tokenize()

    grammar = DictumGrammar(cpp_mode=(args.backend=='cpp'), strict=False)

    rejected = []
    accepted = 0
    total = 0

    for tok in tokens:
        if tok.type == TokenType.EOF:
            break
        token_text = str(tok.value) if tok.value is not None else tok.type.name
        token_type = tok.type.name
        total += 1
        ok = grammar.feed_token(token_text, token_type, strict=False)
        if ok:
            accepted += 1
        else:
            rejected.append({
                'token': token_text,
                'type': token_type,
                'line': tok.line,
                'grammar_state': str(grammar.state) if hasattr(grammar, 'state') else 'unknown',
            })
            if args.verbose:
                sys.stderr.write(f'REJECTED line {tok.line}: {token_text!r} ({token_type})\n')

    result = {
        'ok': len(rejected) == 0,
        'accepted': accepted,
        'total': total,
        'rejected_tokens': rejected[:20],  # cap at 20
    }
    print(json.dumps(result))
    return 0 if result['ok'] else 1

if __name__ == '__main__':
    sys.exit(main())
