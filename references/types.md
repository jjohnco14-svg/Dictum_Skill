# Dictum Type Map

## Primitive Types

| Dictum | C Backend | C++ Backend | Header |
|--------|-----------|-------------|--------|
| `whole number` | `int32_t` | `int32_t` | `<stdint.h>` |
| `count` | `size_t` | `size_t` | `<stddef.h>` |
| `fractional number` | `double` | `double` | built-in |
| `truth value` | `bool` | `bool` | `<stdbool.h>` |
| `byte` | `uint8_t` | `uint8_t` | `<stdint.h>` |
| `text` | `char*` | `const char*` | built-in |
| `handle to bytes` | `void*` | — | built-in |
| `nothing` | `void` | `void` | built-in |
| `u8/u16/u32/u64` | `uint8_t`…`uint64_t` | same | `<stdint.h>` |
| `i32/i64` | `int32_t`/`int64_t` | same | `<stdint.h>` |

## C++-Only Types

| Dictum | C++ | Ownership |
|--------|-----|-----------|
| `unique handle to T` | `std::unique_ptr<T>` | Exclusive, auto-free |
| `shared handle to T` | `std::shared_ptr<T>` | Reference counted |
| `weak handle to T` | `std::weak_ptr<T>` | Non-owning |
| `raw handle to T` | `T*` | Manual |
| `const ref T` | `const T&` | Borrow read-only |
| `ref T` | `T&` | Borrow mutable |
| `move T` | `T&&` | Rvalue |

## Stdlib Handle Types

| Dictum surface | C typedef | Module |
|----------------|-----------|--------|
| `llm handle` | `dictum_llm_handle` | edge-ai |
| `speech handle` | `dictum_speech_handle` | edge-ai |
| `diffusion handle` | `dictum_diffusion_handle` | edge-ai |
| `session handle` | `dictum_session_handle` | ONNX |
| `tensor handle` | `dictum_tensor_handle` | ONNX |
| `pin handle` | `dictum_pin_handle` | embedded |
| `i2c handle` | `dictum_i2c_handle` | embedded |
| `pwm handle` | `dictum_pwm_handle` | embedded |
| `servo handle` | `dictum_servo_handle` | robotics |
| `motor handle` | `dictum_motor_handle` | robotics |
| `pid handle` | `dictum_pid_handle` | robotics |
| `json value` | `dictum_json_value` | Json stdlib |
| `sensor reading` | `dictum_sensor_reading` | embedded |
| `wifi config` | `dictum_wifi_config` | embedded |

## Operator Map

| Dictum | C/C++ |
|--------|-------|
| `the sum of A and B` | `A + B` |
| `the difference of A and B` | `A - B` |
| `the product of A and B` | `A * B` |
| `the quotient of A and B` | `A / B` |
| `the remainder of A by B` | `A % B` |
| `the power of A and B` | `pow(A,B)` |
| `the square root of A` | `sqrt(A)` |
| `A is equal to B` | `A == B` |
| `A is not equal to B` | `A != B` |
| `A is greater than B` | `A > B` |
| `A is less than B` | `A < B` |
| `A is at least B` | `A >= B` |
| `A is at most B` | `A <= B` |
| `A is empty` | `A == NULL` |
| `both X and Y` | `X && Y` |
| `either X or Y` | `X \|\| Y` |
| `not X` | `!X` |
| `the bitwise and of A and B` | `A & B` |
| `the bitwise or of A and B` | `A \| B` |
| `the left shift of A by B` | `A << B` |
| `the right shift of A by B` | `A >> B` |
