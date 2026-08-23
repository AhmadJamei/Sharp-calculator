"""نقطه‌ی ورود برنامه."""

import tkinter as tk

from app import Calculator
from config import BODY_BG, WINDOW_WIDTH, WINDOW_HEIGHT


def main():
    root = tk.Tk()
    root.title("Calculator")
    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    root.configure(bg=BODY_BG)
    root.resizable(False, False)

    Calculator(root)

    root.mainloop()


if __name__ == "__main__":
    main()
