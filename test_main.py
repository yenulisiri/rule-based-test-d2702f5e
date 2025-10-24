import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.assertEqual(self.calculator.add(5.0, 3.0), 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(5.0, 3.0), 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(5.0, 3.0), 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero(self):
        self.assertIsNone(self.calculator.divide(10.0, 0.0))
        self.assertEqual(self.calculator.getResult(), 0.0) # Result should not be modified

    def test_getResult(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator  # Ensure the UI uses the calculator instance

    @patch('builtins.input', side_effect=['1', '5.0', '3.0', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add_and_clear(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Operation: 5.0 + 3.0 = 8.0\nCurrent calculator result: 8.0\nCalculator state has been cleared. Result is now 0.0.\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Operation: 5.0 - 3.0 = 2.0\nCurrent calculator result: 2.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Operation: 5.0 * 3.0 = 15.0\nCurrent calculator result: 15.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Operation: 10.0 / 2.0 = 5.0\nCurrent calculator result: 5.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Error: Division by zero is not allowed.\nCalculation could not be completed successfully.\n"
        self.assertIn(expected_output, mock_stdout.getvalue())
        self.assertNotIn("Current calculator result", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice.", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_getNumberInput_invalid_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Input Error: Please enter a valid floating-point number.", mock_stdout.getvalue())

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='5.5'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 5.5)

    @patch('builtins.input', side_effect=['1', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_add(self, mock_stdout, mock_input):
        self.ui.performCalculation('1')
        expected_output = "Operation: 5.0 + 3.0 = 8.0\nCurrent calculator result: 8.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_subtract(self, mock_stdout, mock_input):
        self.ui.performCalculation('2')
        expected_output = "Operation: 5.0 - 3.0 = 2.0\nCurrent calculator result: 2.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5.0', '3.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_multiply(self, mock_stdout, mock_input):
        self.ui.performCalculation('3')
        expected_output = "Operation: 5.0 * 3.0 = 15.0\nCurrent calculator result: 15.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_divide(self, mock_stdout, mock_input):
        self.ui.performCalculation('4')
        expected_output = "Operation: 10.0 / 2.0 = 5.0\nCurrent calculator result: 5.0\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_divide_by_zero(self, mock_stdout, mock_input):
        self.ui.performCalculation('4')
        expected_output = "Error: Division by zero is not allowed.\nCalculation could not be completed successfully.\n"
        self.assertIn(expected_output, mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()