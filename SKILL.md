---
name: dictum
description: >
  Write, transpile, validate, and compile Dictum programs — a natural-language
  programming language that transpiles to C or C++. Use this skill whenever
  someone wants to build something in Dictum, generate Dictum source code from
  a description, debug a .dict file, or transpile/validate Dictum to C/C++.
  The skill contains the LIVE transpiler engine — Claude can actually run it
  to produce real C output, catch real errors, and emit real Makefiles without
  needing Dictum installed. Always use this skill when .dict files, dictumc,
  or Dictum natural-language syntax appear in the conversation.
metadata:
  tags: dictum, transpiler, c, cpp, natural-language, vibecoding, embedded, cli
---

# Dictum Skill

Dictum is a **natural-language transpiler to C/C++** — write structured
English, get clean portable C11 or C++20. This skill ships the **live engine**
inside `engine/dictumc/`. Claude never simulates transpilation — it runs the
real pipeline.

```
┌─────────────────────┐     ┌─────────────┐     ┌────────────┐
│  .dict source       │────▶│  dictumc    │────▶│  .c / .cpp │
│  (natural language) │     │  (bundled)  │     │  + Makefile│
└─────────────────────┘     └─────────────┘     └────────────┘
        Lexer → Parser → Validator → CEmitter / CppEmitter
```

---

## ⚠️ ABSOLUTE RULES — NEVER BREAK THESE

```
✗ NEVER fake transpile output — always run scripts/transpile.py
✗ NEVER invent Dictum keywords — only syntax in this file is valid
✗ NEVER skip validate before presenting code to the user
✗ NEVER use "set" to declare — "keep" declares, "put"/"set" assigns
✓ Run scripts/transpile.py on every piece of Dictum code written
✓ If transpile fails, fix the error and re-run — never present broken code
✓ Save .dict files to /home/claude/ before transpiling
✓ ALL blocks end with "end <keyword>" — no exceptions
```

---

## How to Use the Bundled Engine

The engine lives at `engine/dictumc/`. Three CLI scripts in `scripts/` expose it:

### Transpile (most common)
```bash
# From source string — pipe via stdin
echo '<dictum source>' | python /path/to/skill/dictum/scripts/transpile.py -

# From file
python scripts/transpile.py hello.dict

# C++ backend
python scripts/transpile.py hello.dict --backend cpp --cpp-std 20

# With stdlib (Http, Json, File, Net, etc.)
python scripts/transpile.py hello.dict --stdlib

# Validate only, no emit
python scripts/transpile.py hello.dict --validate-only

# With plain-English AST summary
python scripts/transpile.py hello.dict --summary
```

Output is JSON: `{ ok, code, warnings, errors, stdlib_headers, makefile, summary }`

### Validate only
```bash
python scripts/validate.py hello.dict
# Output: { ok, errors, warnings, token_count, ast_nodes, ast_summary }
```

### Grammar check (token-level rejection tracing)
```bash
python scripts/grammar_check.py hello.dict
# Output: { ok, accepted, total, rejected_tokens: [{token, line, state}] }
```

### Snippet scaffold
```bash
python scripts/snippet.py hello    # minimal hello world
python scripts/snippet.py http     # Http.get + Json.parse
python scripts/snippet.py llm      # LLM inference
python scripts/snippet.py gpio     # ESP32 blink
python scripts/snippet.py servo    # servo control
python scripts/snippet.py robot    # multi-joint arm
python scripts/snippet.py wifi     # ESP32 WiFi + HTTP
python scripts/snippet.py sensor   # I2C sensor loop
python scripts/snippet.py thread   # threaded worker
python scripts/snippet.py file     # file read/write
python scripts/snippet.py json     # JSON parse/stringify
python scripts/snippet.py tcp      # raw TCP socket
```

---

## Standard Vibe-Coding Workflow

```
1. Generate scaffold:   python scripts/snippet.py <kind> > program.dict
2. Edit .dict source to match user's intent (use syntax below)
3. Validate first:      python scripts/validate.py program.dict
4. Fix any errors shown in JSON "errors" array
5. Transpile:           python scripts/transpile.py program.dict [--stdlib]
6. Write .c file:       extract "code" from JSON → save as program.c
7. Write Makefile:      extract "makefile" from JSON → save as Makefile
8. Show user:           present program.dict + program.c + Makefile
9. If gcc available:    make && ./program
```

**Always run the engine. Never write C by hand.**

---

## Language Quick Reference

### Declare a variable (`keep`)
```dictum
keep X as whole number with value 5
keep Pi as fractional number with value 3.14159
keep Name as text with value "Alice"
keep Active as truth value with value true
keep Buf as handle to bytes with room for 1024
keep Nums as whole number with values 1 and 2 and 3
```

### Assign (`put` / `set`)
```dictum
put 42 into X
set Name to "Bob"
put the sum of X and Y into Z
put 99 into Index at 0 of Nums
put 3.14 into Circle.Radius
```

### Arithmetic
`the sum of A and B` · `the difference of A and B` · `the product of A and B`
`the quotient of A and B` · `the remainder of A by B` · `the power of A and B`
`the square root of A`

### Comparisons
`is equal to` · `is not equal to` · `is greater than` · `is less than`
`is at least` · `is at most` · `is empty`

### Conditionals
```dictum
if X is greater than 0 then:
    print the text "positive" and newline
otherwise:
    print the text "non-positive" and newline
end if
```

### Loops
```dictum
while Counter is less than 10 repeat:
    put the sum of Counter and 1 into Counter
end while

for each Item in Collection repeat:
    print the text Item and newline
end for

repeat 5 times using I:
    print the text "Iter " and I and newline
end repeat
```

### Actions (Functions)
```dictum
action add takes A as whole number, B as whole number produces whole number:
    produce success with the sum of A and B
end action

call add with 3 and 4 giving Result
call greet with "World"          # void — no "giving" clause
```

### Shapes (Structs)
```dictum
shape Point holds:
    X as fractional number
    Y as fractional number
end shape

keep P as Point
put 1.5 into P.X
put 2.5 into P.Y
```

### Error Handling
```dictum
attempt
    call Http.get with Url giving Response
on failure with Err
    print the text "Failed: " and Err and newline
end attempt
```

### Block terminators (mandatory)
`end program` · `end module` · `end action` · `end shape`
`end if` · `end while` · `end for` · `end repeat` · `end attempt`

---

## Type Map (Quick)

| Dictum | C | C++ |
|--------|---|-----|
| `whole number` | `int32_t` | `int32_t` |
| `fractional number` | `double` | `double` |
| `text` | `char*` | `const char*` |
| `truth value` | `bool` | `bool` |
| `count` | `size_t` | `size_t` |
| `byte` | `uint8_t` | `uint8_t` |
| `nothing` | `void` | `void` |
| `handle to bytes` | `void*` | — |
| `unique handle to T` | — | `std::unique_ptr<T>` |
| `shared handle to T` | — | `std::shared_ptr<T>` |

Full table → `references/types.md`

---

## Stdlib Modules (use with `--stdlib` flag)

`Http` · `Json` · `File` · `Console` · `Text` · `Math` · `Net` · `Tls`
· `Thread` · `Mutex` · `Channel` · `Timer` · `Event`

Full API → `references/stdlib.md`

---

## Domain Reference Files (load on demand)

| File | Load when… |
|------|-----------|
| `references/types.md` | Type/operator mapping questions |
| `references/stdlib.md` | Http, Json, File, Net, TLS, threading API |
| `references/backends.md` | C vs C++, cross-compile, CMake, targets |
| `references/edge-ai.md` | LLM, speech, diffusion, ONNX on-device |
| `references/embedded.md` | GPIO, I2C, SPI, PWM, WiFi, BLE, RTOS |
| `references/robotics.md` | Servo, motor, encoder, PID, kinematics |
| `references/grammar.md` | Grammar-constrained generation, Python API |
| `references/errors.md` | Every error type + fix |

---

## Common Fixes

| Error | Fix |
|-------|-----|
| `SyntaxError: unexpected token` | Wrong keyword or missing `end <block>` |
| `ValidationError: type mismatch` | Declared type ≠ assigned value type |
| `ValidationError: undefined variable` | `keep X as ...` before first use |
| `ValidationError: ownership violation` | `release Buffer` at program end |
| Stdlib symbol undefined at gcc link | Use `--stdlib` flag + run `make lib` in stdlib/ |
| `Http.get` crashes at runtime | Install: `apt-get install libcurl4-openssl-dev` |
| C++ template won't compile | Use `--cpp-std 20`, not 17 |
| `produce success with nothing` error | Only in `produces nothing` actions |

Full error guide → `references/errors.md`
