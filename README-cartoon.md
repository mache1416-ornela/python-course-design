# 🎒 Dora Explorer -- Python Turtle Graphics

```{=html}
<p align="center">
```
`<strong>`{=html}A colorful cartoon drawing project made with Python
Turtle`</strong>`{=html}
```{=html}
</p>
```

------------------------------------------------------------------------

## 🌟 About the Project

**Dora Explorer -- Python Turtle Graphics** is a beginner-friendly
Python graphics project that draws a cheerful, Dora-inspired cartoon
character using the built-in `turtle` module.

Instead of using a ready-made picture, the character is created from
scratch with Python code. The program combines colorful shapes, ovals,
circles, lines, and polygons to build the backpack, clothes, shoes,
face, hair, eyes, and smile.

This project is a fun way to explore creative coding and understand how
simple geometric shapes can become a complete cartoon illustration.

## ✨ Project Highlights

-   🎨 A bright sky-blue background.
-   🎒 A purple backpack with shoulder straps.
-   👕 A pink shirt and orange shorts.
-   👟 Pink sneakers with white soles and laces.
-   🗺️ A folded world map with green continent details.
-   😊 A friendly cartoon face with expressive eyes and a happy smile.
-   🖌️ Custom helper functions for drawing ovals, circles, lines, and
    polygons.
-   🐢 Built entirely with Python Turtle graphics.

## 🧰 Technologies Used

  Technology   Purpose
  ------------ --------------------------------------------
  Python 3     Main programming language
  Turtle       Drawing shapes and creating graphics
  Math         Calculating oval coordinates and rotations

**No third-party Python packages are required.** The `turtle` and `math`
modules are included with standard Python installations.

## 📁 Project Structure

Keep the project files organized like this:

``` text
Dora-Explorer/
│
├── dora_explorer.py
└── README.md
```

-   `dora_explorer.py` --- The Python source code that draws the
    character.
-   `README.md` --- Project overview and instructions.

## 🚀 Getting Started

Follow these steps to run the project on your computer.

### 1. Install Python

Install Python 3 if it is not already installed.

Official download: https://www.python.org/downloads/

### 2. Save the Source Code

Copy the complete Python program into a file named:

``` text
dora_explorer.py
```

### 3. Open a Terminal

Open Command Prompt, Terminal, or the terminal inside your code editor.
Navigate to the folder where you saved the project.

### 4. Run the Program

Use this command:

``` bash
python dora_explorer.py
```

If your system uses the `python3` command, run:

``` bash
python3 dora_explorer.py
```

### 5. Enjoy the Drawing!

A Turtle Graphics window will open. The program will draw the character
automatically. Close the graphics window when you are finished.

## 🧩 How the Code Works

The drawing is organized into small sections so that each part of the
character can be understood and edited separately.

  Section              What it draws
  -------------------- --------------------------------------------
  1\. Backpack         Purple backpack and shoulder straps
  2\. Legs and shoes   Legs, white socks, and pink sneakers
  3\. Shorts           Orange shorts
  4\. Shirt            Pink shirt and collar
  5\. Arms             Two arms and a waving hand
  6\. World map        Map paper, fold, and green continents
  7\. Head             Ears and face
  8\. Hair             Dark-brown hair, bangs, and highlights
  9\. Eyes             White eyes, irises, pupils, and highlights
  10\. Eyebrows        Curved eyebrows
  11\. Nose            Small nose
  12\. Cheeks          Pink cheeks
  13\. Smile           Open mouth, teeth, and tongue

### Reusable Drawing Functions

The program defines helper functions to make drawing easier:

-   `move(x, y)` --- Moves the turtle to a position without drawing a
    line.
-   `oval(...)` --- Draws an oval, including rotated ovals.
-   `circle(...)` --- Draws a circle.
-   `line(...)` --- Draws a line with a selected color and width.
-   `poly(...)` --- Draws a filled polygon from a list of points.

Using these functions keeps the code more organized and avoids repeating
the same drawing instructions.

## ⚙️ Customization

You can experiment with the drawing by changing a few values in the
source code:

-   **Background color:** Change `screen.bgcolor("#87CEEB")`.
-   **Window size:** Change `screen.setup(800, 900)`.
-   **Drawing speed:** Change `t.speed(0)`.
-   **Character colors:** Edit the hexadecimal color values used in the
    drawing functions.
-   **Character proportions:** Adjust the coordinates and dimensions of
    the shapes.

For example, you can change the background to lavender:

``` python
screen.bgcolor("#E6E6FA")
```

## 💡 Learning Outcomes

By exploring this project, beginners can practice:

1.  Using Python functions.
2.  Understanding coordinates and positioning.
3.  Drawing geometric shapes with Turtle.
4.  Working with colors and outlines.
5.  Using loops to create smooth curves.
6.  Applying basic mathematics in computer graphics.
7.  Organizing a larger program into readable sections.

## 🛠️ Troubleshooting

**The Turtle window does not open**

-   Make sure Python 3 is installed correctly.
-   Try running the program from a terminal.
-   Check whether your Python installation includes Tk support, which
    Turtle uses for its graphics window.

**The `python` command is not recognized**

-   Try `python3 dora_explorer.py`.
-   Check that Python is installed and added to your system PATH.

**The drawing window closes immediately**

-   Make sure `turtle.done()` is present at the end of the program.

## 🎯 Project Purpose

This project was created for learning and practicing Python programming
in a creative way. It demonstrates that programming is not only about
calculations and logic --- it can also be used to create colorful
drawings and visual artwork.

------------------------------------------------------------------------

## ❤️ Thank You!

Thank you for checking out **Dora Explorer -- Python Turtle Graphics**.

Keep learning, keep experimenting, and keep creating with Python!

```{=html}
<p align="center">
```
`<strong>`{=html}Made with Python 🐍 and Turtle Graphics
🐢`</strong>`{=html}
```{=html}
</p>
```
