# Dictum Edge AI Reference

Load this file when working with LLM, speech, diffusion, or ONNX on-device inference.

## LLM Runtime

```dictum
keep Cfg as llm config
put "cpu" into Cfg.backend       # "cpu" | "gpu"
put 2048 into Cfg.context_size
put 4 into Cfg.threads

keep Model as llm handle
attempt
    call dictum_llm_load with "model.gguf" and Cfg and Model
on failure with Err
    print the text "Load failed: " and Err and newline
    produce success with nothing
end attempt

keep Reply as text with value ""
call dictum_llm_chat with Model and "user" and "Hello!" giving Reply
print the text Reply and newline
call dictum_llm_kv_clear with Model
call dictum_llm_unload with Model
```

| Function | Args | Returns |
|----------|------|---------|
| `dictum_llm_load` | path, config, handle* | result |
| `dictum_llm_chat` | handle, role, content | text |
| `dictum_llm_prompt` | handle, text | result |
| `dictum_llm_generate` | handle, max_tokens | text |
| `dictum_llm_embed` | handle, text | result |
| `dictum_llm_token_count` | handle | count |
| `dictum_llm_kv_clear` | handle | nothing |
| `dictum_llm_unload` | handle | nothing |

## Speech (Whisper)

```dictum
keep Cfg as speech config
put "en" into Cfg.language
put false into Cfg.translate

keep Stt as speech handle
call dictum_speech_load with "whisper.bin" and Cfg and Stt

keep Text as text with value ""
call dictum_speech_transcribe with Stt and AudioHandle giving Text
print the text Text and newline
call dictum_speech_unload with Stt
```

## Diffusion

```dictum
keep Cfg as diffusion config
put 512 into Cfg.width
put 512 into Cfg.height
put 20 into Cfg.steps

keep Model as diffusion handle
call dictum_diffusion_load with "sd-v1-5.ggml" and Cfg and Model

keep Img as image handle
call dictum_diffusion_txt2img with Model and "sunset" and "" and Img
call dictum_diffusion_save with Img and "output.png"
call dictum_diffusion_free with Img
call dictum_diffusion_unload with Model
```

## ONNX Runtime

```dictum
keep Session as session handle
call dictum_runtime_session with "model.onnx" and "cpu" and Session

keep Desc as tensor desc
put 1 into Desc.dims
put 128 into Desc.d_0
put "float32" into Desc.kind

keep Input as tensor handle
call dictum_runtime_tensor with Desc and Input

keep Output as tensor handle
call dictum_runtime_run with Session and Input and Output

keep Score as whole number
call dictum_runtime_tensor_get with Output and 0 giving Score
print the text "Score: " and Score and newline
call dictum_runtime_free with Session
```
