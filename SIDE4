import tkinter as tk


class Calculator:
    def __init__(self, root):
        # Configure the main application window.
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)

        # Store the current number and the calculation state.
        self.display_value = tk.StringVar(value="0")
        self.first_operand = None
        self.pending_operator = None
        self.waiting_for_operand = True
        self.last_operand = None
        self.last_operator = None

        # Create the read-only display.
        display = tk.Entry(
            root,
            textvariable=self.display_value,
            font=("Arial", 24),
            justify=tk.RIGHT,
            state="readonly",
            readonlybackground="white",
            width=14,
            bd=8,
        )
        display.grid(row=0, column=0, columnspan=4, padx=8, pady=8, sticky="nsew")

        # Create the digit and operator buttons.
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("÷", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("×", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("−", 3, 3),
            ("C", 4, 0), ("0", 4, 1), (".", 4, 2), ("+", 4, 3),
        ]

        for label, row, column in buttons:
            # Choose the correct callback for each button type.
            if label.isdigit():
                command = lambda digit=label: self.input_digit(digit)
            elif label == ".":
                command = self.input_decimal
            elif label == "C":
                command = self.clear
            else:
                command = lambda operation=label: self.set_operator(operation)

            tk.Button(
                root,
                text=label,
                font=("Arial", 18),
                width=4,
                height=2,
                command=command,
            ).grid(row=row, column=column, padx=4, pady=4, sticky="nsew")

        # Create the equals button across all four columns.
        tk.Button(
            root,
            text="=",
            font=("Arial", 18, "bold"),
            height=2,
            command=self.calculate_result,
        ).grid(row=5, column=0, columnspan=4, padx=4, pady=(4, 8), sticky="nsew")

    def input_digit(self, digit):
        """Add a digit to the display or start a new number."""
        current = self.display_value.get()

        # A digit entered after an error starts a new calculation.
        if current == "Cannot divide by zero":
            self.clear()
            current = "0"

        if self.waiting_for_operand or current == "0":
            self.display_value.set(digit)
        else:
            self.display_value.set(current + digit)

        self.waiting_for_operand = False

    def input_decimal(self):
        """Add a decimal point without allowing duplicate decimals."""
        current = self.display_value.get()

        # A decimal entered after an error starts a new calculation.
        if current == "Cannot divide by zero":
            self.clear()
            current = "0"

        if self.waiting_for_operand:
            self.display_value.set("0.")
            self.waiting_for_operand = False
        elif "." not in current:
            self.display_value.set(current + ".")

    def set_operator(self, operation):
        """Store an operator and prepare for the next operand."""
        try:
            current_value = float(self.display_value.get())
        except ValueError:
            return

        # Chained operations calculate the previous pair before storing a new operator.
        if (
            self.pending_operator is not None
            and not self.waiting_for_operand
            and self.first_operand is not None
        ):
            result = self.apply_operation(
                self.first_operand,
                current_value,
                self.pending_operator,
            )
            if result is None:
                self.show_error()
                return

            current_value = result
            self.display_value.set(self.format_result(result))

        self.first_operand = current_value
        self.pending_operator = operation
        self.waiting_for_operand = True

    def calculate_result(self):
        """Calculate a result and allow equals to repeat the last operation."""
        if self.pending_operator is None or self.first_operand is None:
            return

        try:
            current_value = float(self.display_value.get())
        except ValueError:
            return

        if self.waiting_for_operand:
            # If equals is pressed repeatedly, reuse the last operand and operator.
            if self.last_operand is None or self.last_operator is None:
                return
            first_operand = current_value
            second_operand = self.last_operand
            operator = self.last_operator
        else:
            # The first equals press uses the entered second operand.
            first_operand = self.first_operand
            second_operand = current_value
            operator = self.pending_operator
            self.last_operand = second_operand
            self.last_operator = operator

        result = self.apply_operation(first_operand, second_operand, operator)
        if result is None:
            self.show_error()
            return

        self.display_value.set(self.format_result(result))
        self.first_operand = result
        self.pending_operator = operator
        self.waiting_for_operand = True

    @staticmethod
    def apply_operation(first, second, operation):
        """Apply one of the four arithmetic operations."""
        if operation == "+":
            return first + second
        if operation == "−":
            return first - second
        if operation == "×":
            return first * second
        if operation == "÷":
            if second == 0:
                return None
            return first / second
        return None

    @staticmethod
    def format_result(value):
        """Format floating-point values for a clean calculator display."""
        return f"{value:.12g}"

    def show_error(self):
        """Show a divide-by-zero error and reset calculation state."""
        self.display_value.set("Cannot divide by zero")
        self.first_operand = None
        self.pending_operator = None
        self.waiting_for_operand = True
        self.last_operand = None
        self.last_operator = None

    def clear(self):
        """Clear the display and reset all stored calculation values."""
        self.display_value.set("0")
        self.first_operand = None
        self.pending_operator = None
        self.waiting_for_operand = True
        self.last_operand = None
        self.last_operator = None


def main():
    """Create the tkinter window and start the event loop."""
    root = tk.Tk()
    Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
