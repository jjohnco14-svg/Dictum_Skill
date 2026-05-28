# Dictum Error Reference

## How to read transpile output

```bash
python scripts/transpile.py foo.dict
# Returns JSON: { ok, code, errors, warnings, ... }
# If ok=false, "errors" array has the messages.
# If ok=true, "warnings" may still have non-fatal issues.
```

## SyntaxError Patterns

| Message | Cause | Fix |
|---------|-------|-----|
| `unexpected token '<X>'` | Wrong keyword or C-style syntax | Use Dictum keywords only |
| `expected 'end if'` | Missing block terminator | Add `end if` / `end while` / etc. |
| `Unterminated string` | Missing closing quote | Close the `"..."` |
| `Invalid dedent` | Mismatched indentation | Use consistent 4-space indent |

## ValidationError Patterns

| Message | Fix |
|---------|-----|
| `type mismatch: cannot initialize 'X' (whole number) with text` | Match declared type: `keep X as text with value "hello"` |
| `undefined variable 'X'` | `keep X as whole number` before `put 5 into X` |
| `ownership violation: handle 'Buf' not released` | Add `release Buf` before `end program` |
| `use-after-free: 'Buf' used after release` | Read before releasing |
| `call 'greet' — unexpected giving clause` | Action `produces nothing` — drop `giving Result` |
| `call 'add' — missing giving clause` | Action `produces whole number` — add `giving Result` |

## Block Terminator Map

| Opens with | Must close with |
|------------|----------------|
| `if ... then:` | `end if` |
| `while ... repeat:` | `end while` |
| `for each ... repeat:` | `end for` |
| `repeat N times using I:` | `end repeat` |
| `attempt` | `end attempt` |
| `action ...:` | `end action` |
| `shape ... holds:` | `end shape` |
| `program ...:` | `end program` |
| `module ...:` | `end module` |

## Linker / GCC Errors

| Error | Fix |
|-------|-----|
| `undefined reference to 'dictum_http_get'` | Run `cd engine/stdlib && make lib`; use `--stdlib` |
| `cannot find -lcurl` | `sudo apt-get install libcurl4-openssl-dev` |
| `cannot find -lssl` | `sudo apt-get install libssl-dev` |
| `'std::unique_ptr' is not a member of 'std'` | Use `--backend cpp --cpp-std 20` |
| `error: 'concepts' requires C++20` | Add `--cpp-std 20` |

## Diagnostic Workflow

```bash
# Step 1: validate only (fast)
python scripts/validate.py foo.dict

# Step 2: if ok, transpile
python scripts/transpile.py foo.dict

# Step 3: if grammar errors, trace token-by-token
python scripts/grammar_check.py foo.dict --verbose

# Step 4: inspect generated C
python scripts/transpile.py foo.dict | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['code'])"
```
