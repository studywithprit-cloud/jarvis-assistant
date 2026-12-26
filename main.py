"""Run the starter assistant with typed commands and no extra dependencies."""

from datetime import datetime, date, timedelta
import argparse


def answer(command, now=None):
    command = " ".join(command.lower().split()).rstrip("?.!")
    now = datetime.now() if now is None else now
    if command.startswith("days "):
        try:
            offset = int(command[5:])
            target = now.date() + timedelta(days=offset)
        except (ValueError, OverflowError):
            return "Enter a whole number of days within the calendar range."
        return f"{target.isoformat()} ({target:%A})."
    if command.startswith("until "):
        try:
            target = date.fromisoformat(command[6:])
        except ValueError:
            return "Enter a calendar date as until YYYY-MM-DD."
        days = (target - now.date()).days
        if days == 0:
            return "Today."
        unit = "day" if abs(days) == 1 else "days"
        return f"{abs(days)} {unit} " + ("remaining." if days > 0 else "ago.")
    if command.startswith("in "):
        try:
            minutes = int(command[3:])
            if not 1 <= minutes <= 10080:
                raise ValueError
            end = now + timedelta(minutes=minutes)
        except (ValueError, OverflowError):
            return "Use in MINUTES with a whole number from 1 to 10080."
        return f"Local finish: {end:%Y-%m-%d %H:%M}."
    if command == "help":
        return "Try hello, time, date, days OFFSET, until YYYY-MM-DD, in MINUTES, or quit."
    if command in {"hello", "hi"}:
        return "Hello! Type help to see the available commands."
    if command in {"time", "what time is it", "date", "what is the date"}:
        if command in {"time", "what time is it"}:
            return f"Local time: {now:%H:%M:%S}."
        return f"Local date: {now:%Y-%m-%d}."
    return "Unknown command. Type help to see the available commands."


def main():
    parser = argparse.ArgumentParser(description="Offline date and study time helper")
    parser.add_argument("command", nargs="*")
    args = parser.parse_args()
    if args.command:
        print(answer(" ".join(args.command)))
        return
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
