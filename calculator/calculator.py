class Calculator:
    def evaluate(self, expression):
        if not expression or expression.isspace():
            return None
        
        # Validate the expression
        if not self.is_valid_expression(expression):
            raise ValueError("Invalid expression")

        try:
            return eval(expression)
        except (SyntaxError, NameError, TypeError, ZeroDivisionError) as e:
            raise ValueError(f"Invalid expression: {e}")

    def is_valid_expression(self, expression):
        # Allow only digits, operators, and spaces
        allowed_chars = set("0123456789+-*/. ")
        if not set(expression).issubset(allowed_chars):
            return False
        
        # Check for consecutive operators or invalid sequences
        for i in range(len(expression) - 1):
            if expression[i] in "+-*/" and expression[i+1] in "+-*/":
                return False
        
        return True