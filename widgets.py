"""
ویجت‌های سفارشی رابط گرافیکی: دکمه‌های گرد با سایه، دکمه‌ی دوتایی و سوییچ کشویی.

این‌ها فقط مسئول ظاهر و دریافت کلیک هستن؛ منطق محاسبه در ماژول engine.py قرار داره.
"""

import tkinter as tk

from config import BODY_BG, DEFAULT_BG, DARK_BG, MAIN_FONT, DUAL_FONT


def round_rect(canvas, x1, y1, x2, y2, radius=14, **kwargs):
    """رسم یک مستطیل با گوشه‌ی گرد روی Canvas (با create_polygon هموار)."""
    points = [
        x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
        x2, y2 - radius, x2, y2, x2 - radius, y2, x1 + radius, y2,
        x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


def darken(hex_color, factor=0.85):
    """رنگ رو کمی تیره‌تر می‌کنه (برای افکت فشرده‌شدن دکمه هنگام کلیک)."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (int(c * factor) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


class Button:
    """یک دکمه‌ی مربعی/مستطیلی با گوشه‌ی گرد، سایه و اندازه‌ی دقیق پیکسلی."""

    def __init__(self, parent, text, command, width, height, position,
                 bg=DEFAULT_BG, fg="white", font=MAIN_FONT,
                 radius=14, shadow=True, parent_bg=BODY_BG):
        pad = 6
        self.canvas = tk.Canvas(parent, width=width + pad, height=height + pad,
                                 bg=parent_bg, highlightthickness=0)
        self.canvas.place(x=position[0], y=position[1])

        if shadow:
            round_rect(self.canvas, 4, 4, width + 4, height + 4,
                       radius=radius, fill="#9a9a9a", outline="")

        self.rect = round_rect(self.canvas, 0, 0, width, height,
                               radius=radius, fill=bg, outline="")
        self.text_id = self.canvas.create_text(width / 2, height / 2, text=text,
                                                fill=fg, font=font)

        for item in (self.rect, self.text_id):
            self.canvas.tag_bind(item, "<Button-1>", lambda e: command())

        self.canvas.bind("<ButtonPress-1>", lambda e: self.canvas.itemconfig(self.rect, fill=darken(bg)))
        self.canvas.bind("<ButtonRelease-1>", lambda e: self.canvas.itemconfig(self.rect, fill=bg))


class DualButton:
    """دکمه‌ی دو-منظوره داخل یک بدنه (مثل کلید −/= یا +/= در ماشین‌حساب واقعی)."""

    def __init__(self, parent, first_text, second_text, first_command, second_command,
                 width, height, position, bg=DARK_BG, fg="white",
                 font=DUAL_FONT, radius=14, shadow=True,
                 orientation="vertical", parent_bg=BODY_BG):
        pad = 6
        self.canvas = tk.Canvas(parent, width=width + pad, height=height + pad,
                                 bg=parent_bg, highlightthickness=0)
        self.canvas.place(x=position[0], y=position[1])

        if shadow:
            round_rect(self.canvas, 4, 4, width + 4, height + 4,
                       radius=radius, fill="#9a9a9a", outline="")

        self.rect = round_rect(self.canvas, 0, 0, width, height,
                               radius=radius, fill=bg, outline="")

        if orientation == "vertical":
            first_zone, second_zone = (0, 0, width, height / 2), (0, height / 2, width, height)
            first_pos, second_pos = (width / 2, height * 0.27), (width / 2, height * 0.73)
        else:
            first_zone, second_zone = (0, 0, width / 2, height), (width / 2, 0, width, height)
            first_pos, second_pos = (width * 0.27, height / 2), (width * 0.73, height / 2)

        first_text_id = self.canvas.create_text(*first_pos, text=first_text, fill=fg, font=font)
        second_text_id = self.canvas.create_text(*second_pos, text=second_text, fill=fg, font=font)
        first_zone_id = self.canvas.create_rectangle(*first_zone, fill="", outline="")
        second_zone_id = self.canvas.create_rectangle(*second_zone, fill="", outline="")

        for item in (first_zone_id, first_text_id):
            self.canvas.tag_bind(item, "<Button-1>", lambda e: first_command())
        for item in (second_zone_id, second_text_id):
            self.canvas.tag_bind(item, "<Button-1>", lambda e: second_command())


class ModeSwitch:
    """سوییچ کشویی چندحالته، داخل باکس مخصوص به خودش (شبیه سوییچ‌های بالای ماشین‌حساب واقعی)."""

    def __init__(self, parent, label_text, states=3, position=(0, 0),
                 width=140, height=60, bg=BODY_BG, on_change=None):
        self.frame = tk.Frame(parent, bg=bg, width=width, height=height)
        self.frame.place(x=position[0], y=position[1])
        self.frame.pack_propagate(False)  # سوییچ همیشه داخل باکس خودش می‌مونه

        tk.Label(self.frame, text=label_text, bg=bg, font=("Arial", 9)).pack(side="top", pady=(4, 0))

        self.var = tk.IntVar(value=0)
        self.on_change = on_change
        self.scale = tk.Scale(
            self.frame, from_=0, to=states - 1, orient="horizontal",
            variable=self.var, showvalue=False,
            length=width - 24, sliderlength=16, bg=bg,
            troughcolor="#888888", highlightthickness=0,
            command=self._handle_change
        )
        self.scale.pack(side="top", pady=(2, 0))

    def _handle_change(self, value):
        if self.on_change:
            self.on_change(int(value))

    def get(self):
        return self.var.get()
