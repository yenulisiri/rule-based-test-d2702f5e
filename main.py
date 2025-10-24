class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("DEBUG: Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"DEBUG: Performing addition: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"DEBUG: Performing subtraction: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"DEBUG: Performing multiplication: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0.0:
            print("Error: Division by zero is not allowed.")
            return None  # Return None to indicate failure
        self.result = a / b
        print(f"DEBUG: Performing division: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        print(f"DEBUG: Retrieving current result: {self.result}")
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("DEBUG: Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self) -> None:
        self.calculator = Calculator()
        print("DEBUG: CalculatorUI initialized and ready to start.")
    def start(self) -> None:
        print("Welcome to the Simple Command-Line Calculator!")
        running = True
        while running:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                print("Exiting calculator application. Goodbye!")
                running = False
            elif choice == '5':
                self.calculator.clear()
                print("Calculator state has been cleared. Result is now 0.0.")
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("-" * 40) # Separator for better readability
    def showMenu(self) -> None:
        print("\\n--- Calculator Menu ---")
        print("1. Add two numbers")
        print("2. Subtract two numbers")
        print("3. Multiply two numbers")
        print("4. Divide two numbers")
        print("5. Clear current result")
        print("6. Exit application")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value_str = input(prompt).strip()
                return float(value_str)
            except ValueError:
                print("Input Error: Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        print(f"DEBUG: Preparing for operation based on choice '{choice}'.")
        num1 = self.getNumberInput("Enter the first number: ")
        num2 = self.getNumberInput("Enter the second number: ")
        result = None
        operation_symbol = ""
        if num1 is None or num2 is None: # In case getNumberInput returned None (though it loops until valid)
            print("Invalid number input detected. Operation cancelled.")
            return
        if choice == '1':
            result = self.calculator.add(num1, num2)
            operation_symbol = "+"
        elif choice == '2':
            result = self.calculator.subtract(num1, num2)
            operation_symbol = "-"
        elif choice == '3':
            result = self.calculator.multiply(num1, num2)
            operation_symbol = "*"
        elif choice == '4':
            result = self.calculator.divide(num1, num2)
            operation_symbol = "/"
        if result is not None:
            print(f"Operation: {num1} {operation_symbol} {num2} = {result}")
            print(f"Current calculator result: {self.calculator.getResult()}")
        else:
            print("Calculation could not be completed successfully.")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

