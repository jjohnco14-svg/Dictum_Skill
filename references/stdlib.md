# Dictum Stdlib — Live API Reference

Auto-generated from `engine/dictumc/stdlib_registry.py`.
Use with `--stdlib` flag. Run `cd engine/stdlib && make lib` once.

## Console  (`dictum_console.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Console.read_line` | `dictum_console_read_line` | — | `text` |
| `Console.write` | `dictum_console_write` | text | `nothing` |
| `Console.write_line` | `dictum_console_write_line` | text | `nothing` |

## File  (`dictum_file.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `File.delete` | `dictum_file_delete` | text | `truth value` |
| `File.exists` | `dictum_file_exists` | text | `truth value` |
| `File.list` | `dictum_file_list` | text | `text` |
| `File.read` | `dictum_file_read` | text | `text` |
| `File.write` | `dictum_file_write` | text, text | `truth value` |

## Http  (`dictum_http.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Http.delete` | `dictum_http_delete` | text | `text` |
| `Http.get` | `dictum_http_get` | text | `text` |
| `Http.headers` | `dictum_http_headers` | text | `text` |
| `Http.patch` | `dictum_http_patch` | text, text | `text` |
| `Http.post` | `dictum_http_post` | text, text | `text` |
| `Http.post_form` | `dictum_http_post_form` | text, text | `text` |
| `Http.put` | `dictum_http_put` | text, text | `text` |

## Json  (`dictum_json.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Json.array_length` | `dictum_json_array_length` | whole number, text | `whole number` |
| `Json.destroy` | `dictum_json_destroy` | whole number | `nothing` |
| `Json.get` | `dictum_json_get` | whole number, text | `text` |
| `Json.get_at` | `dictum_json_get_at` | whole number, text, whole number | `text` |
| `Json.get_bool` | `dictum_json_get_bool` | whole number, text | `truth value` |
| `Json.get_float` | `dictum_json_get_float` | whole number, text | `decimal number` |
| `Json.get_float_at` | `dictum_json_get_float_at` | whole number, text, whole number | `decimal number` |
| `Json.get_int` | `dictum_json_get_int` | whole number, text | `whole number` |
| `Json.get_int_at` | `dictum_json_get_int_at` | whole number, text, whole number | `whole number` |
| `Json.get_object_at` | `dictum_json_get_object_at` | whole number, text, whole number | `whole number` |
| `Json.get_path` | `dictum_json_get_path` | whole number, text | `text` |
| `Json.get_string` | `dictum_json_get_string` | whole number, text | `text` |
| `Json.length` | `dictum_json_length` | whole number | `whole number` |
| `Json.parse` | `dictum_json_parse` | text | `whole number` |
| `Json.set` | `dictum_json_set` | whole number, text, text | `truth value` |
| `Json.stringify` | `dictum_json_stringify` | whole number | `text` |

## LLM  (`dictum_llm.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `LLM.infer` | `dictum_llm_infer` | model_handle, text | `text` |
| `LLM.load` | `dictum_llm_load` | text | `model_handle` |
| `LLM.unload` | `dictum_llm_unload` | model_handle | `nothing` |

## Math  (`math.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Math.abs` | `fabs` | fractional number | `fractional number` |
| `Math.ceil` | `ceil` | fractional number | `fractional number` |
| `Math.cos` | `cos` | fractional number | `fractional number` |
| `Math.exp` | `exp` | fractional number | `fractional number` |
| `Math.floor` | `floor` | fractional number | `fractional number` |
| `Math.log` | `log` | fractional number | `fractional number` |
| `Math.pow` | `pow` | fractional number, fractional number | `fractional number` |
| `Math.round` | `round` | fractional number | `fractional number` |
| `Math.sin` | `sin` | fractional number | `fractional number` |
| `Math.sqrt` | `sqrt` | fractional number | `fractional number` |

## Mutex  (`dictum_mutex.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Mutex.create` | `dictum_mutex_create` | — | `mutex_handle` |
| `Mutex.lock` | `dictum_mutex_lock` | mutex_handle | `nothing` |
| `Mutex.unlock` | `dictum_mutex_unlock` | mutex_handle | `nothing` |

## Net  (`dictum_net.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Net.accept` | `dictum_net_accept` | net_socket | `net_socket` |
| `Net.close` | `dictum_net_close` | net_socket | `nothing` |
| `Net.connect` | `dictum_net_connect` | text, whole number | `net_socket` |
| `Net.listen` | `dictum_net_listen` | whole number | `net_socket` |
| `Net.receive` | `dictum_net_receive` | net_socket | `text` |
| `Net.send` | `dictum_net_send` | net_socket, text | `whole number` |

## Robot  (`dictum_robotics.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Robot.move` | `dictum_robot_move` | motor_command | `nothing` |
| `Robot.sensor` | `dictum_robot_sensor` | — | `sensor_reading` |
| `Robot.state` | `dictum_robot_state` | — | `robot_state` |

## Speech  (`dictum_speech.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Speech.stt` | `dictum_speech_stt` | — | `text` |
| `Speech.tts` | `dictum_speech_tts` | text | `nothing` |

## Text  (`dictum_text.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Text.compare` | `dictum_text_compare` | text, text | `whole number` |
| `Text.concat` | `dictum_text_concat` | text, text | `text` |
| `Text.contains` | `dictum_text_contains` | text, text | `truth value` |
| `Text.copy` | `dictum_text_copy` | text, text | `text` |
| `Text.ends_with` | `dictum_text_ends_with` | text, text | `truth value` |
| `Text.find` | `dictum_text_find` | text, text | `whole number` |
| `Text.find_from` | `dictum_text_find_from` | text, text, whole number | `whole number` |
| `Text.format` | `dictum_text_format` | text, text | `text` |
| `Text.from_float` | `dictum_text_from_float` | decimal number | `text` |
| `Text.from_int` | `dictum_text_from_int` | whole number | `text` |
| `Text.from_number` | `dictum_text_from_int` | whole number | `text` |
| `Text.grapheme_length` | `dictum_text_grapheme_length` | text | `whole number` |
| `Text.grapheme_reverse` | `dictum_text_grapheme_reverse` | text | `text` |
| `Text.grapheme_slice` | `dictum_text_grapheme_slice` | text, whole number, whole number | `text` |
| `Text.join` | `dictum_text_join` | text, text | `text` |
| `Text.length` | `dictum_text_length` | text | `whole number` |
| `Text.normalize` | `dictum_text_normalize` | text | `text` |
| `Text.replace` | `dictum_text_replace` | text, text, text | `text` |
| `Text.slice` | `dictum_text_slice` | text, whole number, whole number | `text` |
| `Text.split` | `dictum_text_split` | text, text | `text list` |
| `Text.starts_with` | `dictum_text_starts_with` | text, text | `truth value` |
| `Text.to_float` | `dictum_text_to_float` | text | `decimal number` |
| `Text.to_lower` | `dictum_text_to_lower` | text | `text` |
| `Text.to_number` | `dictum_text_to_int` | text | `whole number` |
| `Text.to_upper` | `dictum_text_to_upper` | text | `text` |
| `Text.trim` | `dictum_text_trim` | text | `text` |
| `Text.utf8_length` | `dictum_text_utf8_length` | text | `whole number` |

## Thread  (`dictum_thread.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Thread.join` | `dictum_thread_join` | thread_handle | `nothing` |
| `Thread.start` | `dictum_thread_start` | action taking nothing produces nothing | `thread_handle` |

## Tls  (`dictum_tls.h`)

| Dictum call | C function | Args | Returns |
|-------------|-----------|------|---------|
| `Tls.close` | `dictum_tls_close` | tls_context | `nothing` |
| `Tls.handshake` | `dictum_tls_handshake` | tls_context | `truth value` |
| `Tls.receive` | `dictum_tls_receive` | tls_context | `text` |
| `Tls.send` | `dictum_tls_send` | tls_context, text | `whole number` |
| `Tls.wrap` | `dictum_tls_wrap` | net_socket | `tls_context` |

