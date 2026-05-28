# Dictum Backend Selection

## C vs C++ Feature Matrix

| Feature | C | C++ |
|---------|---|-----|
| Structs (`shape`) | ✅ | ✅ |
| Methods on shapes | ❌ | ✅ `method` inside `shape` |
| Inheritance | ❌ | ✅ `shape Dog is a Animal` |
| Smart pointers | ❌ | ✅ `unique/shared handle to T` |
| Templates | ❌ | ✅ `action takes A as any Type` (C++20) |
| Lambdas / closures | ❌ | ✅ |
| Exceptions in `attempt` | ❌ (error codes) | ✅ try/catch |
| Embedded targets | ✅ all | ⚠️ RPi5 + desktop only |
| WebAssembly | ✅ | ❌ |

## CLI Flags

```bash
# C backend (default)
python scripts/transpile.py foo.dict --backend c

# C++ C++20
python scripts/transpile.py foo.dict --backend cpp --cpp-std 20

# With stdlib
python scripts/transpile.py foo.dict --backend c --stdlib

# Emit Makefile (in JSON "makefile" key)
python scripts/transpile.py foo.dict   # makefile always in output JSON
```

## Cross-Compile Targets

| Target | Flag | Platform |
|--------|------|----------|
| ESP32-S3 | `--target esp32s3` | AI + WiFi |
| ESP32 | `--target esp32` | General IoT |
| STM32F4 | `--target stm32f4` | Motor control |
| STM32H7 | `--target stm32h7` | High-perf embedded |
| RP2040 | `--target rp2040` | Raspberry Pi Pico |
| nRF52840 | `--target nrf52840` | BLE wearables |
| WebAssembly | `--target wasm32` | Browser/WASI |

Pass target via `dictumc_cli.py` (the `scripts/transpile.py` wrapper uses the Python API directly — for cross-compile targets, call `engine/dictumc_cli.py` instead).

## C++ Extras

```dictum
# Class with method
shape Circle holds:
    Radius as fractional number
    method area produces fractional number:
        produce success with the product of 3.14159 and the power of Radius and 2
    end method
end shape

# Inheritance
shape Animal holds:
    method speak produces text:
        produce success with "unknown"
    end method
end shape

shape Dog is a Animal holds:
    method speak produces text:
        produce success with "woof"
    end method
end shape

# Generic (C++20)
action swap_values takes A as any Type, B as any Type produces nothing:
    keep Temp as Type
    put A into Temp
    put B into A
    put Temp into B
end action
```
