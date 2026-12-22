# Jarvis Voice Architecture

**Status:** Approved implementation direction for the first local voice milestone; detailed runtime integration remains pending.

## Goal

Provide voice interaction without depending on a per-minute hosted realtime API. Local processing is the default. This removes provider usage quotas and usage-based API charges from ordinary conversations, but does not make compute, power, hardware, or availability unlimited.

## Runtime pipeline

1. Browser or device captures microphone audio and sends it to the Jarvis backend on the user's trusted network.
2. Local speech-to-text (STT) converts audio to text. Initial candidate: faster-whisper.
3. The existing Python core assembles the conversation and modular system prompt.
4. Ollama runs the selected local language model and returns the response.
5. Local text-to-speech (TTS) generates speech. Initial candidate: Piper.
6. The interface plays audio and supports stop/cancel. True full-duplex interruption and low-latency turn-taking are later milestones.

## Component boundaries

- `SpeechToText`: audio bytes -> transcript, with language and timeout configuration.
- `LanguageModelProvider`: existing chat/tool contract; Ollama remains the default local provider.
- `TextToSpeech`: response text -> audio bytes.
- `VoiceSession`: coordinates capture, transcription, response generation, playback, cancellation, and session state.

Speech components must be replaceable independently. Do not mix microphone/UI code into the assistant core.

## Deployment targets

- **Desktop PC:** primary inference host. Run Ollama, STT, TTS, and the Python backend here.
- **Meta Quest 3:** client only. Use its browser for microphone capture and audio playback; do not plan to run the full language model locally on the headset.
- **Average smartphone:** client only. Use the browser or a thin app to connect to the PC/server. Local inference on a typical phone is not a baseline requirement.
- **Remote access:** use a trusted VPN such as a private mesh network. Never expose Ollama's unauthenticated local port directly to the public internet. Add authentication, TLS, rate limits, and explicit network policy before public hosting.

## Quality compared with hosted realtime systems

A local STT -> LLM -> TTS pipeline can provide strong answers, but it will not automatically match a hosted realtime model's natural interruption handling, streaming, prosody, latency, or multimodal conversation. Model quality depends on the selected local model and hardware. Keep the provider interface open so a cloud realtime provider can be added as an optional fallback, not a required dependency.

## First implementation sequence

1. Modular prompt loading and tests.
2. Provider interfaces and health checks.
3. Local STT adapter and short audio upload endpoint.
4. Local TTS adapter and streaming/playback endpoint.
5. Voice session state, cancellation, and browser controls.
6. Latency measurements and device compatibility tests.
7. Optional wake-word detection only after privacy and false-trigger behavior are reviewed.

## Explicit non-goals for the first voice milestone

- Always-on microphone or wake-word listener.
- Cloud-hosted mandatory inference.
- Supabase or cloud memory before local memory requirements are defined.
- Direct public exposure of the Ollama API.
- Claiming feature parity with OpenAI Realtime before measured tests.
