# Dictum — Claude Code Skill

> **Natural-language programming that compiles to C/C++.**  
> Write structured English, get clean portable C11 or C++20.

This repository is a **Claude Code skill** — install it once and Claude will be able to write, transpile, validate, and compile real `.dict` programs without any simulation.

```
┌─────────────────────┐     ┌─────────────┐     ┌────────────┐
│  .dict source       │────▶│  dictumc    │────▶│  .c / .cpp │
│  (natural language) │     │  (bundled)  │     │  + Makefile│
└─────────────────────┘     └─────────────┘     └────────────┘
        Lexer → Parser → Validator → CEmitter / CppEmitter
```

---

## Install

```bash
# In your Claude Code project root:
npx create-dictum-skill
```

That's it. Claude Code picks up the skill automatically on the next session.

### Options

```bash
npx create-dictum-skill --force    # overwrite an existing install
npx create-dictum-skill --dry-run  # preview what would be copied
```

---

## What gets installed

```
.claude/skills/dictum/
├── SKILL.md              ← skill manifest (Claude reads this)
├── engine/
│   ├── dictumc/          ← live Python transpiler engine
│   │   ├── lexer.py
│   │   ├── parser.py
│   │   ├── validator.py
│   │   ├── emit_c.py
│   │   ├── emit_cpp.py
│   │   └── ...
│   └── stdlib/           ← C header library (Http, Json, File, Net…)
├── references/           ← domain docs (types, stdlib, embedded, robotics…)
└── scripts/              ← CLI wrappers Claude calls directly
    ├── transpile.py
    ├── validate.py
    ├── grammar_check.py
    └── snippet.py
```

---

## Usage

Once installed, just ask Claude Code naturally:

```
"Write a Dictum program that reads a JSON file and prints each key."
"Transpile my robot.dict to C++ with the stdlib."
"Debug the SyntaxError in arm_control.dict."
"Generate a Dictum snippet for an ESP32 WiFi + HTTP request."
```

Claude will run the **real engine** — not simulate output.

---

## Dictum Language Taste

```dictum
program HelloWorld

keep Count as whole number with value 0

while Count is less than 5 repeat:
    print the text "Iteration " and Count and newline
    put the sum of Count and 1 into Count
end while

end program
```

Transpiles to clean C11:

```c
#include <stdint.h>
#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int32_t Count = 0;
    while (Count < 5) {
        printf("Iteration %d\n", Count);
        Count = Count + 1;
    }
    return 0;
}
```

---

## Supported targets

| Target | Flag |
|--------|------|
| C11 (default) | `--backend c` |
| C++17 | `--backend cpp --cpp-std 17` |
| C++20 | `--backend cpp --cpp-std 20` |
| With stdlib | `--stdlib` |
| Validate only | `--validate-only` |

## Stdlib modules

`Http` · `Json` · `File` · `Console` · `Text` · `Math` · `Net` · `Tls`  
`Thread` · `Mutex` · `Channel` · `Timer` · `Event` · `Csv` · `Shm`

## Domain support

- **Embedded / IoT** — GPIO, I2C, SPI, PWM, RTOS, ESP32, Arduino
- **Edge AI** — LLM inference, ONNX, speech, diffusion
- **Robotics** — servo, motor, encoder, PID, kinematics
- **Polyglot** — bind Dictum modules to Python / JS / Rust

---

## Requirements

- **Claude Code** (the skill is inert without it)
- **Python 3.9+** — for the transpiler engine
- **gcc / g++** — optional, only if you want Claude to compile & run locally

---

## License

Apache 2.0
