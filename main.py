"""Run the starter assistant with typed commands and no extra dependencies."""

from datetime import datetime


def answer(command, now=None):
    command = command.strip().lower().rstrip("?.!")
    if command == "help":
        return "Try hello, time, date, or quit."
    if command in {"hello", "hi"}:
        return "Hello! Type help to see the available commands."
    if command in {"time", "what time is it", "date", "what is the date"}:
        now = datetime.now() if now is None else now
        if command in {"time", "what time is it"}:
            return f"Local time: {now:%H:%M:%S}."
        return f"Local date: {now:%Y-%m-%d}."
    return "Unknown command. Type help to see the available commands."


def main():
    print("Jarvis Assistant. Type help for commands or quit to exit.")
    while True:
        try:
            command = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if command.strip().lower() in {"exit", "quit"}:
            return
        if command.strip():
            print(answer(command))


if __name__ == "__main__":
    main()
