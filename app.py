"""کلاس اصلی رابط گرافیکی: چیدمان دکمه‌ها و اتصال‌شون به CalculatorEngine."""

import tkinter as tk

from config import (
    BODY_BG, BLUE_BG, DARK_BG, RED_BG, SMALL_FONT,
    BUTTON, GAP, COL_W, WINDOW_WIDTH, WINDOW_HEIGHT, FRAME_WIDTH, FRAME_HEIGHT,
)
from display import Display
from engine import CalculatorEngine
from widgets import Button, DualButton, ModeSwitch


class Calculator:
    def __init__(self, root):
        self.root = root
        self.engine = CalculatorEngine()

        self.display = Display(root, width=FRAME_WIDTH, height=FRAME_HEIGHT)

        self.buttons_frame = tk.Frame(root, bg=BODY_BG, width=WINDOW_WIDTH,
                                       height=WINDOW_HEIGHT - FRAME_HEIGHT)
        self.buttons_frame.pack(fill="both", expand=True)
        self.buttons_frame.pack_propagate(False)

        self._build_sliders()
        self._build_buttons()
        self._refresh_display()

    # ---------- سوییچ‌های کشویی ----------
    def _build_sliders(self):
        labels = ["K\u2022", "\u21915/4\u2193", "F320A", "\u03a3\u2022"]
        slider_w, gap, start_x, y = 150, 10, 20, 10
        self.sliders = []
        for i, text in enumerate(labels):
            x = start_x + i * (slider_w + gap)
            self.sliders.append(ModeSwitch(self.buttons_frame, text, states=3,
                                            position=(x, y), width=slider_w, height=55))

    # ---------- چیدمان دکمه‌ها ----------
    def _build_buttons(self):
        C0 = 20
        C1 = C0 + COL_W
        C2 = C1 + COL_W
        C3 = C2 + COL_W
        C4 = C3 + COL_W
        C_OP = C4 + COL_W
        C5 = C_OP + COL_W
        C6 = C5 + COL_W

        TOP_H = 45
        R0 = 90
        R1 = R0 + TOP_H + GAP
        R2 = R1 + COL_W
        R3 = R2 + COL_W
        R4 = R3 + COL_W

        # ---- ردیف بالا ----
        Button(self.buttons_frame, "R\u00b7CI", self._do(self.engine.memory_recall),
               COL_W - GAP, TOP_H, (C_OP, R0), bg=BLUE_BG, font=SMALL_FONT)
        Button(self.buttons_frame, "+I", lambda: self._todo("+I"),
               COL_W - GAP, TOP_H, (C5, R0), bg=BLUE_BG, font=SMALL_FONT)
        Button(self.buttons_frame, "CA", self._do(self.engine.clear),
               COL_W - GAP, TOP_H, (C6, R0), bg=DARK_BG, font=SMALL_FONT)

        # ---- ردیف ۱ ----
        Button(self.buttons_frame, "IC", lambda: self._todo("IC"), BUTTON, BUTTON, (C0, R1))
        Button(self.buttons_frame, "\u2192", lambda: self._todo("→"), BUTTON, BUTTON, (C1, R1))
        Button(self.buttons_frame, "7", self._digit("7"), BUTTON, BUTTON, (C2, R1))
        Button(self.buttons_frame, "8", self._digit("8"), BUTTON, BUTTON, (C3, R1))
        Button(self.buttons_frame, "9", self._digit("9"), BUTTON, BUTTON, (C4, R1))
        Button(self.buttons_frame, "MU", lambda: self._todo("MU"), BUTTON, BUTTON, (C5, R1))
        Button(self.buttons_frame, "CM", self._do(self.engine.memory_clear), BUTTON, BUTTON, (C6, R1), bg=BLUE_BG)

        DualButton(self.buttons_frame, "\u2212", "=",
                   self._op("-"), self._do(self.engine.calculate),
                   BUTTON, BUTTON * 2 + GAP, (C_OP, R1), bg=RED_BG, orientation="horizontal")

        # ---- ردیف ۲ ----
        Button(self.buttons_frame, "\u221a", self._do(self.engine.sqrt), BUTTON, BUTTON, (C0, R2))
        Button(self.buttons_frame, "CE", self._do(self.engine.clear_entry), BUTTON, BUTTON, (C1, R2))
        Button(self.buttons_frame, "4", self._digit("4"), BUTTON, BUTTON, (C2, R2))
        Button(self.buttons_frame, "5", self._digit("5"), BUTTON, BUTTON, (C3, R2))
        Button(self.buttons_frame, "6", self._digit("6"), BUTTON, BUTTON, (C4, R2))
        Button(self.buttons_frame, "%", self._do(self.engine.percent), BUTTON, BUTTON, (C5, R2))
        Button(self.buttons_frame, "RM", self._do(self.engine.memory_recall), BUTTON, BUTTON, (C6, R2), bg=BLUE_BG)

        # ---- ردیف ۳ ----
        Button(self.buttons_frame, "+/\u2212", lambda: self._todo("+/-"), BUTTON, BUTTON, (C0, R3))
        Button(self.buttons_frame, "1", self._digit("1"), BUTTON, BUTTON, (C2, R3))
        Button(self.buttons_frame, "2", self._digit("2"), BUTTON, BUTTON, (C3, R3))
        Button(self.buttons_frame, "3", self._digit("3"), BUTTON, BUTTON, (C4, R3))
        Button(self.buttons_frame, "\u00f7", self._op("/"), BUTTON, BUTTON, (C5, R3))
        Button(self.buttons_frame, "M\u2212", self._do(self.engine.memory_subtract), BUTTON, BUTTON, (C6, R3), bg=BLUE_BG)

        DualButton(self.buttons_frame, "+", "=",
                   self._op("+"), self._do(self.engine.calculate),
                   BUTTON, BUTTON * 2 + GAP, (C_OP, R3), bg=DARK_BG, orientation="vertical")

        # ---- ردیف ۴ ----
        Button(self.buttons_frame, "ON/C", self._do(self.engine.clear), BUTTON, BUTTON, (C0, R4))
        Button(self.buttons_frame, "0", self._digit("0"), COL_W * 2 - GAP, BUTTON, (C1, R4))
        Button(self.buttons_frame, "00", self._digit("00"), BUTTON, BUTTON, (C3, R4))
        Button(self.buttons_frame, ".", self._digit("."), BUTTON, BUTTON, (C4, R4))
        Button(self.buttons_frame, "\u00d7", self._op("*"), BUTTON, BUTTON, (C5, R4))
        Button(self.buttons_frame, "M+", self._do(self.engine.memory_add), BUTTON, BUTTON, (C6, R4), bg=BLUE_BG)

    # ---------- کمک‌کننده‌ها برای وصل کردن دکمه‌ها به engine ----------
    def _digit(self, value):
        return self._do(lambda: self.engine.press_digit(value))

    def _op(self, symbol):
        return self._do(lambda: self.engine.operator(symbol))

    def _do(self, func):
        """یه تابع رو طوری می‌پیچه که بعد از اجرا، صفحه نمایش خودکار به‌روزرسانی بشه."""
        def wrapped():
            func()
            self._refresh_display()
        return wrapped

    def _refresh_display(self):
        self.display.set_value(self.engine.display_value)

    def _todo(self, name):
        print(f"{name} کلیک شد (هنوز پیاده‌سازی نشده)")
