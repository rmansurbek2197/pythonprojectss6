class ArithmeticExpressionInterpreter:
    def __init__(self, expression):
        self.expression = expression
        self.variables = {}

    def interpret(self):
        tokens = self.tokenize(self.expression)
        result = self.evaluate(tokens)
        return result

    def tokenize(self, expression):
        tokens = []
        current_token = ''
        for char in expression:
            if char in '+-*/()':
                if current_token:
                    tokens.append(current_token)
                    current_token = ''
                tokens.append(char)
            elif char == ' ':
                if current_token:
                    tokens.append(current_token)
                    current_token = ''
            else:
                current_token += char
        if current_token:
            tokens.append(current_token)
        return tokens

    def evaluate(self, tokens):
        output_queue = []
        operator_stack = []
        for token in tokens:
            if token not in '+-*/()':
                output_queue.append(float(token))
            elif token == '(':
                operator_stack.append(token)
            elif token == ')':
                while operator_stack[-1] != '(':
                    output_queue.append(operator_stack.pop())
                operator_stack.pop()
            else:
                while (operator_stack and 
                        operator_stack[-1] in '+-*/' and 
                        self.get_precedence(operator_stack[-1]) >= self.get_precedence(token)):
                    output_queue.append(operator_stack.pop())
                operator_stack.append(token)
        while operator_stack:
            output_queue.append(operator_stack.pop())
        return self.compute_output_queue(output_queue)

    def get_precedence(self, operator):
        if operator in '+-':
            return 1
        elif operator in '*/':
            return 2

    def compute_output_queue(self, output_queue):
        stack = []
        for token in output_queue:
            if isinstance(token, float):
                stack.append(token)
            else:
                operand2 = stack.pop()
                operand1 = stack.pop()
                if token == '+':
                    result = operand1 + operand2
                elif token == '-':
                    result = operand1 - operand2
                elif token == '*':
                    result = operand1 * operand2
                elif token == '/':
                    result = operand1 / operand2
                stack.append(result)
        return stack[0]

def main():
    interpreter = ArithmeticExpressionInterpreter("2+3*4")
    result = interpreter.interpret()
    print(result)

    interpreter = ArithmeticExpressionInterpreter("(2+3)*4")
    result = interpreter.interpret()
    print(result)

    interpreter = ArithmeticExpressionInterpreter("10/2+3*4")
    result = interpreter.interpret()
    print(result)

if __name__ == "__main__":
    main()