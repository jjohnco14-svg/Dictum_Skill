# Dictum Grammar-Constrained Generation

## What it does

Token-level masking — the LLM can only emit valid Dictum tokens at each step.
Eliminates hallucinated keywords (`function`, `var`, `{`, `}`) entirely.

## CLI

```bash
python scripts/transpile.py foo.dict --grammar        # strict mode
python scripts/grammar_check.py foo.dict --verbose    # trace rejections
```

## Python API (for LLM integration)

```python
import sys
sys.path.insert(0, 'engine')
from dictumc.grammar import DictumGrammar

grammar = DictumGrammar(cpp_mode=False, strict=True)

for token_text, token_type in your_token_stream:
    accepted = grammar.feed_token(token_text, token_type, strict=True)
    if not accepted:
        # token rejected — constrain LLM logits here

# Speculative decoding:
checkpoint = grammar.checkpoint()
# ... try speculative tokens ...
# if rejected: grammar.rollback(checkpoint)
```

## LLM Prompt Template

```
Write a Dictum v5 program that: [describe task]

Rules:
- ONLY these keywords: program, module, shape, action, keep, put, set, call,
  print, if/otherwise/end if, while/end while, for each/end for,
  repeat/end repeat, attempt/on failure/end attempt, produce success with,
  end program
- Declare: keep X as <type> with value <val>
- Assign:  put <val> into X   OR   set X to <val>
- Call:    call action_name with args giving Result
- Types:   whole number, fractional number, text, truth value, count, byte, nothing
- EVERY block must close: end if, end while, end action, end program, etc.
- No C code. No semicolons. No braces. No invented keywords.
```

## Grammar Invariants

```
✓ Every if     → end if
✓ Every while  → end while
✓ Every for    → end for
✓ Every repeat → end repeat
✓ Every attempt → end attempt
✓ Every action → end action
✓ Every shape  → end shape
✓ Every program → end program
✗ No statement on same line as colon
✗ No semicolons or braces
✗ No C-style types (int, float, char)
```
