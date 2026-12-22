# Jarvis Voice Architecture

**Status:** First local voice loop implemented; wake-word and remote clients remain future work.

## Current local pipeline

1. Browser captures up to 30 seconds from the microphone after the user presses the button.
2. The backend runs faster-whisper locally (German, default model `small`, CPU int8).
3. The existing Python assistant sends the transcript to the local Ollama model.
4. The browser uses a voice marked as local by the browser, if available, to read the response.

The first faster-whisper model download requires internet access. Audio after installation is processed locally. The first transcription may take longer while the model is loaded into memory.

## Component boundaries

- `FasterWhisperSTT`: audio bytes -> German transcript.
- `LanguageModelProvider`: existing Ollama chat/tool contract.
- Browser speech synthesis: local browser voice only; no Piper adapter yet.
- `VoiceSession`: not yet implemented as a separate streaming/cancellation component.

## Next milestones

1. Wake-word detection that runs locally while idle.
2. Replace browser speech synthesis with a managed local Piper adapter.
3. Voice session state, cancellation and interruption.
4. Secure authenticated network access for Quest 3 and smartphones.
5. Latency measurements and device compatibility tests.

## Privacy and security

The current web server binds to `127.0.0.1` only. Do not expose Ollama or the Jarvis server directly to the public internet. A wake-word detector must process microphone audio locally; it should not upload idle audio or invoke the LLM before the wake phrase.
