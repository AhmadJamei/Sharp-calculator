"""صفحه نمایش بالای ماشین‌حساب: نوار عنوان تیره + صفحه‌ی دیجیتال."""

import tkinter as tk
import tkinter.font as tkfont

from config import DIGITAL_FONT_FAMILY, DISPLAY_OUTER_BG, DISPLAY_INNER_BG


class Display:
    def __init__(self, root, width, height, outer_bg=DISPLAY_OUTER_BG, inner_bg=DISPLAY_INNER_BG):
        self.outer_frame = tk.Frame(root, bg=outer_bg, width=width, height=height)
        self.outer_frame.pack(fill="x", expand=False, side="top")
        self.outer_frame.pack_propagate(False)

        tk.Label(self.outer_frame, text="SHARP", font=("Arial", 16, "bold"),
                 bg=outer_bg, fg="white").place(x=15, y=15)
        tk.Label(self.outer_frame, text="COMPET QS-2130", font=("Arial", 10),
                 bg=outer_bg, fg="#cccccc").place(x=110, y=20)

        self.inner_frame = tk.Frame(self.outer_frame, bg=inner_bg, width=width - 40, height=height - 100)
        self.inner_frame.place(relx=0.5, rely=1.0, anchor="s", y=-20)
        self.inner_frame.pack_propagate(False)

        # فونت دیجیتال - slant="roman" صراحتاً مانع کج (ایتالیک) شدن می‌شه
        self.digital_font = tkfont.Font(family=DIGITAL_FONT_FAMILY, size=34,
                                         weight="bold", slant="roman")

        self.label = tk.Label(
            self.inner_frame, text="0.",
            font=self.digital_font,
            bg=inner_bg, fg="#222222", anchor="e"
        )
        self.label.pack(fill="both", expand=True, padx=15)

    def set_value(self, text):
        self.label.config(text=text)
