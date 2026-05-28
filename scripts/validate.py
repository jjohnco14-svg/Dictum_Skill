#!/usr/bin/env python3
"""
dictum-validate — validate Dictum source and return structured diagnostics.

Usage:
  python scripts/validate.py <source_or_file>

Output JSON:
  { ok: bool, errors: [...], warnings: [...], token_count: int, ast_summary: str }
"""
import sys, os, json, argparse

ENGINE_DIR = os.path.join(os.path.dirname(__file__), '..', 'engine')
sys.path.insert(0, ENGINE_DIR)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('source', nargs='?')
    p.add_argument('--backend', choices=['c','cpp'], default='c')
    p.add_argument('--strict', action='store_true', help='Grammar-constrained strict mode')
    args = p.parse_args()

    if args.source and args.source != '-':
        if not os.path.exists(args.source):
            print(json.dumps({'ok': False, 'errors': [f'File not found: {args.source}']}))
            return 1
        with open(args.source, encoding='utf-8') as f:
            source = f.read()
    else:
        source = sys.stdin.read()

    from dictumc.lexer import Lexer
    from dictumc.parser import Parser
    from dictumc.validator import Validator, ValidationError
    from dictumc.grammar import DictumGrammar

    try:
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        token_count = len(tokens)

        grammar = DictumGrammar(cpp_mode=(args.backend=='cpp'), strict=True) if args.strict else None
        parser = Parser(tokens, grammar=grammar)
        ast = parser.parse()

        validator = Validator(cpp_mode=(args.backend=='cpp'))
        ok, errors, warnings = validator.validate(ast)

        # Build a plain-English AST summary
        summary_lines = []
        for node in ast:
            kind = type(node).__name__
            name = getattr(node, 'name', '')
            summary_lines.append(f'{kind}: {name}' if name else kind)

        print(json.dumps({
            'ok': ok,
            'errors': errors,
            'warnings': warnings,
            'token_count': token_count,
            'ast_nodes': len(ast),
            'ast_summary': ', '.join(summary_lines),
        }))
    except SyntaxError as e:
        print(json.dumps({'ok': False, 'errors': [f'SyntaxError: {e}'], 'warnings': []}))
        return 1
    except Exception as e:
        print(json.dumps({'ok': False, 'errors': [f'InternalError: {e}'], 'warnings': []}))
        return 1

if __name__ == '__main__':
    sys.exit(main())
