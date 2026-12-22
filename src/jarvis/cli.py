"""Terminal interface for the first Jarvis version."""

import sys

from jarvis.config import Settings
from jarvis.providers.ollama import OllamaProvider, ProviderError


SYSTEM_PROMPT = (
    "You are Jarvis, a concise, reliable personal AI assistant. "
    "Answer in the language used by the user. Be clear about uncertainty."
)


def main() -> int:
    try:
        settings = Settings.from_env()
    except ValueError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    provider = OllamaProvider(
        host=settings.ollama_host,
        model=settings.model,
        timeout=settings.timeout,
    )
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print(f"Jarvis v0.1.0 | model: {settings.model}")
    print("Type /exit to quit or /reset to clear the conversation.\n")

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nJarvis: Session ended.")
            return 0

        if not user_text:
            continue
        if user_text.lower() in {"/exit", "exit", "quit"}:
            print("Jarvis: Session ended.")
            return 0
        if user_text.lower() == "/reset":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("Jarvis: Conversation context cleared.")
            continue

        messages.append({"role": "user", "content": user_text})
        try:
            answer = provider.chat(messages)
        except ProviderError as exc:
            messages.pop()
            print(f"Jarvis error: {exc}", file=sys.stderr)
            continue

        messages.append({"role": "assistant", "content": answer})
        print(f"Jarvis: {answer}\n")


if __name__ == "__main__":
    raise SystemExit(main())
