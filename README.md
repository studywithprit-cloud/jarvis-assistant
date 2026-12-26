# Jarvis study assistant

Plan a study block or count days to a deadline from the terminal. Uses Python 3.11 and the standard library. Commands stay on your machine.

~~~sh
python main.py in 25
python main.py until 2030-06-15
python main.py
python -m unittest -v
~~~

Interactive commands include help, hello, time, date and quit. Finish times use local wall time and can cross midnight. The assistant prints a time without scheduling an alarm.

## Try the new behavior

Use days 14 for a deadline two weeks ahead or days -7 for the same weekday last week. The calculation uses your local calendar.
