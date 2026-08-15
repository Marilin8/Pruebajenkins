import unittest

class CalculatorLogic:
    def __init__(self):
        self.display = '0'

    def append_number(self, num):
        if self.display == '0':
            self.display = str(num)
        else:
            self.display += str(num)

    def append_operator(self, op):
        if self.display[-1] in '+-*/':
            self.display = self.display[:-1] + op
        else:
            self.display += op

    def clear_display(self):
        self.display = '0'

    def calculate(self):
        try:
            result = eval(self.display)
            self.display = str(result)
        except Exception:
            self.display = 'Error'


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = CalculatorLogic()

    def test_initial_state(self):
        self.assertEqual(self.calc.display, '0')

    def test_append_number(self):
        self.calc.append_number('7')
        self.calc.append_number('5')
        self.assertEqual(self.calc.display, '75')

    def test_addition(self):
        self.calc.append_number('8')
        self.calc.append_operator('+')
        self.calc.append_number('2')
        self.calc.calculate()
        self.assertEqual(self.calc.display, '10')

    def test_subtraction(self):
        self.calc.append_number('9')
        self.calc.append_operator('-')
        self.calc.append_number('4')
        self.calc.calculate()
        self.assertEqual(self.calc.display, '5')

    def test_multiplication(self):
        self.calc.append_number('6')
        self.calc.append_operator('*')
        self.calc.append_number('7')
        self.calc.calculate()
        self.assertEqual(self.calc.display, '42')

    def test_division(self):
        self.calc.append_number('8')
        self.calc.append_operator('/')
        self.calc.append_number('2')
        self.calc.calculate()
        self.assertEqual(self.calc.display, '4.0')

    def test_operator_replacement(self):
        self.calc.append_number('5')
        self.calc.append_operator('+')
        self.calc.append_operator('-')
        self.assertEqual(self.calc.display, '5-')

    def test_clear_display(self):
        self.calc.append_number('9')
        self.calc.clear_display()
        self.assertEqual(self.calc.display, '0')

    def test_error_handling(self):
        self.calc.append_number('5')
        self.calc.append_operator('/')
        self.calc.append_number('0')
        self.calc.calculate()
        self.assertEqual(self.calc.display, 'Error')

if __name__ == '__main__':
    unittest.main()