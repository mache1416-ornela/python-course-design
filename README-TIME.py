🕒 Python Turtle Digital Clock

A simple, colorful digital clock built entirely with Python's built-in turtle graphics module. It draws the current system time (hours, minutes, and seconds) as seven-segment style digits and automatically updates every second.

✨ Features

· Seven-Segment Display: Uses turtle graphics to draw digits in a classic 7-segment style.
· Real-Time Updates: Automatically fetches the current local time (HH-MM-SS) and refreshes every second.
· Color-Coded Units:
  · Hours indicator (时) in Red
  · Minutes indicator (分) in Green
  · Seconds indicator (秒) in Yellow
· No External Dependencies: Uses only Python's standard library (turtle and time).

📋 Prerequisites

· Python 3.x installed on your computer.
· No additional packages need to be installed (no pip install required).

🚀 How to Run

1. Save the code into a file named timer.py (or clock.py).
2. Open a terminal or command prompt.
3. Run the script:

```bash
python timer.py
```

4. A full-screen (1920x1080) turtle graphics window will open and start drawing the time.

🛠️ How It Works

· drawGap() & drawLine(draw): Helper functions that create small gaps between segments and draw individual line segments of the digit.
· drawDigit(d): Maps numbers 0-9 to specific segments using if-else conditions.
· drawDate(date): Parses the formatted time string and draws digits or Chinese time unit labels (时, 分, 秒).
· init(): Sets up the canvas size (1920x1080), pen size, and starting position.
· main(): The main loop that clears the screen, fetches the current time, draws it, waits 1 second, and repeats.

📝 Notes & Customization

· Resolution: The canvas is set to 1920x1080. If your screen is smaller, you can change this in the init() function (turtle.setup(width, height, startx, starty)).
· Animation Speed: turtle.getscreen().tracer(30, 0) makes drawing instantaneous. If you want to watch the drawing process, remove or change that line.
· Time Format: The code uses "%H-%M-%S+". The -, =, and + symbols are used as delimiters to trigger drawing the Chinese unit labels.
· Speed: The turtle drawing speed is set to 10 in init().

📄 License

This project is free to use and modify for personal or educational purposes.
