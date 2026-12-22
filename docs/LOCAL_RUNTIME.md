# Local Runtime and Device Support

## Recommended default

The user's desktop PC is the inference host. Ollama serves the language model; a local STT process (initially faster-whisper) and local TTS process (initially Piper) handle speech. The browser is a thin client.

## Device roles

| Device | Role | Expected capability |
|---|---|---|
| Desktop PC with dedicated GPU | Host | Runs LLM, STT, TTS, API and memory. Main performance target. |
| Meta Quest 3 | Client | Browser microphone, controls, audio playback and display. Not the primary LLM host. |
| Typical smartphone | Client | Browser microphone, controls and playback over Wi-Fi or secure remote connection. Not the primary LLM host. |

## Limits

Local use avoids third-party API quotas and per-minute API billing, but is bounded by available GPU/CPU/RAM, model size, thermal limits, power, and host uptime. If the desktop sleeps or is offline, clients cannot reach it. Remote access needs a secure VPN or an authenticated gateway; do not publish Ollama's port directly.

## Realtime expectations

The initial pipeline is turn-based: capture -> transcribe -> generate -> synthesize -> play. It can be useful and high quality, but it is not equivalent to a native realtime speech-to-speech model. Streaming, barge-in, echo cancellation, and natural turn-taking need separate engineering and measurement.
