"""
منطق خالص ماشین‌حساب.

این ماژول عمداً هیچ وابستگی‌ای به tkinter یا هیچ رابط گرافیکی دیگه‌ای نداره،
تا بشه رفتار محاسباتی رو کاملاً مستقل و با unittest تست کرد.
"""

import math


class CalculatorEngine:
    """پیاده‌سازی حالت دو-عملوندی، شبیه به رفتار یک ماشین‌حساب رومیزی واقعی."""

    def __init__(self):
        self.current_entry = ""     # عددی که در حال تایپ شدنه
        self.stored_value = None    # عملوند اول ذخیره‌شده
        self.pending_op = None      # عملگر در انتظار ('+', '-', '*', '/')
        self.memory = 0.0
        self.error = False

    # ---------- خروجی قابل‌نمایش ----------
    @property
    def display_value(self):
        if self.error:
            return "خطا"
        text = self.current_entry if self.current_entry != "" else "0"
        return self.format_number(text)

    # ---------- قالب‌بندی عدد ----------
    @staticmethod
    def format_number(text):
        """جدا کردن هر ۳ رقم سمت چپ اعشار با کاما (مثل 12,345.67)."""
        if text in ("", "-", "."):
            return text
        neg = text.startswith("-")
        body = text[1:] if neg else text
        int_part, _, frac_part = body.partition(".")
        if int_part == "":
            int_part = "0"
        try:
            int_part = f"{int(int_part):,}"
        except ValueError:
            return text
        result = int_part + ("." + frac_part if "." in body else "")
        return ("-" if neg else "") + result

    @staticmethod
    def trim(value):
        """تبدیل float به رشته‌ی تمیز (بدون صفرهای اضافه)."""
        if value == int(value):
            return str(int(value))
        return str(round(value, 8))

    # ---------- ورودی اعداد ----------
    def press_digit(self, digit):
        if self.error:
            self.clear()
        if digit == "." and "." in self.current_entry:
            return
        if digit == "00" and self.current_entry == "":
            digit = "0"
        self.current_entry += digit

    # ---------- عملگرهای دو عملوندی ----------
    def operator(self, op):
        if self.error:
            self.clear()
            return
        if self.current_entry == "" and self.stored_value is None:
            return

        if self.stored_value is not None and self.pending_op is not None and self.current_entry != "":
            self._compute()
        elif self.current_entry != "":
            self.stored_value = float(self.current_entry)

        self.pending_op = op
        self.current_entry = ""  # عدد اول پاک می‌شه و منتظر عدد دوم می‌مونه

    def calculate(self):
        if self.error:
            self.clear()
            return
        if self.pending_op is None or self.stored_value is None:
            return
        self._compute()
        self.pending_op = None

    def _compute(self):
        try:
            a = self.stored_value
            b = float(self.current_entry) if self.current_entry != "" else self.stored_value
            result = {
                "+": a + b,
                "-": a - b,
                "*": a * b,
                "/": a / b,
            }[self.pending_op]
            self.stored_value = result
            self.current_entry = self.trim(result)
        except ZeroDivisionError:
            self._fail()
        except Exception:
            self._fail()

    def _fail(self):
        self.error = True
        self.current_entry = ""
        self.stored_value = None
        self.pending_op = None

    # ---------- توابع ویژه ----------
    def percent(self):
        if self.current_entry == "":
            return
        self.current_entry = self.trim(float(self.current_entry) / 100)

    def sqrt(self):
        if self.current_entry == "":
            return
        try:
            self.current_entry = self.trim(math.sqrt(float(self.current_entry)))
        except ValueError:
            self._fail()

    def clear(self):
        self.current_entry = ""
        self.stored_value = None
        self.pending_op = None
        self.error = False

    def clear_entry(self):
        self.current_entry = ""

    # ---------- حافظه ----------
    def memory_add(self):
        if self.current_entry != "":
            self.memory += float(self.current_entry)

    def memory_subtract(self):
        if self.current_entry != "":
            self.memory -= float(self.current_entry)

    def memory_recall(self):
        self.current_entry = self.trim(self.memory)

    def memory_clear(self):
        self.memory = 0.0
