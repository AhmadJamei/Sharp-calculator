"""
تست‌های واحد برای CalculatorEngine.

اجرا:
    python -m unittest discover -s tests -t .
"""

import sys
import os
import unittest

# اضافه کردن پوشه‌ی اصلی پروژه به مسیر جستجو، تا بشه engine رو import کرد
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from engine import CalculatorEngine


class TestBasicArithmetic(unittest.TestCase):
    def setUp(self):
        self.calc = CalculatorEngine()

    def test_addition(self):
        self.calc.press_digit("1")
        self.calc.press_digit("2")
        self.calc.operator("+")
        self.calc.press_digit("3")
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "15")

    def test_subtraction(self):
        for d in "50":
            self.calc.press_digit(d)
        self.calc.operator("-")
        for d in "20":
            self.calc.press_digit(d)
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "30")

    def test_multiplication(self):
        self.calc.press_digit("6")
        self.calc.operator("*")
        self.calc.press_digit("7")
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "42")

    def test_division(self):
        for d in "10":
            self.calc.press_digit(d)
        self.calc.operator("/")
        self.calc.press_digit("4")
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "2.5")

    def test_division_by_zero_sets_error(self):
        self.calc.press_digit("5")
        self.calc.operator("/")
        self.calc.press_digit("0")
        self.calc.calculate()
        self.assertTrue(self.calc.error)
        self.assertEqual(self.calc.display_value, "خطا")

    def test_operator_clears_first_number_and_waits_for_second(self):
        # طبق رفتار موردنظر: بعد از زدن عملگر، عدد اول از صفحه پاک می‌شه
        for d in "1234":
            self.calc.press_digit(d)
        self.calc.operator("+")
        self.assertEqual(self.calc.current_entry, "")
        for d in "56":
            self.calc.press_digit(d)
        self.assertEqual(self.calc.display_value, "56")
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "1,290")

    def test_chained_operations(self):
        # 2 + 3 * 4  (بدون تقدم عملگرها، مثل ماشین‌حساب واقعی: ((2+3)*4)=20)
        self.calc.press_digit("2")
        self.calc.operator("+")
        self.calc.press_digit("3")
        self.calc.operator("*")
        self.calc.press_digit("4")
        self.calc.calculate()
        self.assertEqual(self.calc.display_value, "20")


class TestSpecialFunctions(unittest.TestCase):
    def setUp(self):
        self.calc = CalculatorEngine()

    def test_percent(self):
        for d in "50":
            self.calc.press_digit(d)
        self.calc.percent()
        self.assertEqual(self.calc.display_value, "0.5")

    def test_sqrt(self):
        for d in "81":
            self.calc.press_digit(d)
        self.calc.sqrt()
        self.assertEqual(self.calc.display_value, "9")

    def test_sqrt_negative_sets_error(self):
        self.calc.press_digit("-")  # عدد منفی به‌صورت مستقیم قابل تایپ نیست، پس شبیه‌سازی می‌کنیم
        self.calc.current_entry = "-4"
        self.calc.sqrt()
        self.assertTrue(self.calc.error)

    def test_clear_resets_everything(self):
        for d in "123":
            self.calc.press_digit(d)
        self.calc.operator("+")
        self.calc.clear()
        self.assertEqual(self.calc.current_entry, "")
        self.assertIsNone(self.calc.stored_value)
        self.assertIsNone(self.calc.pending_op)

    def test_clear_entry_keeps_stored_value(self):
        self.calc.press_digit("5")
        self.calc.operator("+")
        self.calc.press_digit("9")
        self.calc.clear_entry()
        self.assertEqual(self.calc.current_entry, "")
        self.assertEqual(self.calc.stored_value, 5)


class TestMemory(unittest.TestCase):
    def setUp(self):
        self.calc = CalculatorEngine()

    def test_memory_add_and_recall(self):
        self.calc.press_digit("7")
        self.calc.memory_add()
        self.calc.clear_entry()
        self.calc.memory_recall()
        self.assertEqual(self.calc.display_value, "7")

    def test_memory_subtract(self):
        self.calc.press_digit("1")
        self.calc.press_digit("0")
        self.calc.memory_add()      # memory = 10
        self.calc.clear_entry()
        self.calc.press_digit("3")
        self.calc.memory_subtract()  # memory = 7
        self.calc.clear_entry()
        self.calc.memory_recall()
        self.assertEqual(self.calc.display_value, "7")

    def test_memory_clear(self):
        self.calc.press_digit("5")
        self.calc.memory_add()
        self.calc.memory_clear()
        self.calc.clear_entry()
        self.calc.memory_recall()
        self.assertEqual(self.calc.display_value, "0")


class TestFormatting(unittest.TestCase):
    def test_thousands_separator(self):
        self.assertEqual(CalculatorEngine.format_number("12345"), "12,345")
        self.assertEqual(CalculatorEngine.format_number("1234567.89"), "1,234,567.89")

    def test_negative_number_formatting(self):
        self.assertEqual(CalculatorEngine.format_number("-2500"), "-2,500")

    def test_small_number_unaffected(self):
        self.assertEqual(CalculatorEngine.format_number("42"), "42")


if __name__ == "__main__":
    unittest.main()
