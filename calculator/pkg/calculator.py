import operator

class Calculator:
    def __init__(self):
        pass

    def calculate(self, expression):
        ops = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv
        }
        precedence = {
            '+': 1,
            '-': 1,
            '*': 2,
            '/': 2
        }

        def tokenize(expression):
            tokens = []
            current_number = ''
            for char in expression:
                if char.isdigit() or char == '.':
                    current_number += char
                elif char in ops:
                    if current_number:
                        tokens.append(float(current_number))
                        current_number = ''
                    tokens.append(char)
                elif char == '(': 
                    if current_number:
                        tokens.append(float(current_number))
                        current_number = ''
                    tokens.append(char)
                elif char == ')':
                    if current_number:
                        tokens.append(float(current_number))
                        current_number = ''
                    tokens.append(char)
                elif char.isspace():
                    continue
                else:
                    raise ValueError(f"Invalid character: {char}")
            if current_number:
                tokens.append(float(current_number))
            return tokens

        def shunting_yard(tokens):
            output_queue = []
            operator_stack = []
            for token in tokens:
                if isinstance(token, float):
                    output_queue.append(token)
                elif token in ops:
                    while (operator_stack and operator_stack[-1] in ops and
                           precedence[token] <= precedence[operator_stack[-1]]):
                        output_queue.append(operator_stack.pop())
                    operator_stack.append(token)
                elif token == '(': 
                    operator_stack.append(token)
                elif token == ')':
                    while operator_stack and operator_stack[-1] != '(': 
                        output_queue.append(operator_stack.pop())
                    if not operator_stack:
                        raise ValueError("Mismatched parentheses")
                    operator_stack.pop()  # Remove the '('  
            while operator_stack:
                if operator_stack[-1] == '(' or operator_stack[-1] == ')':
                    raise ValueError("Mismatched parentheses")
                output_queue.append(operator_stack.pop())
            return output_queue

        def evaluate_rpn(queue):
            stack = []
            for token in queue:
                if isinstance(token, float):
                    stack.append(token)
                elif token in ops:
                    if len(stack) < 2:
                        raise ValueError("Not enough operands for operator")
                    operand2 = stack.pop()
                    operand1 = stack.pop()
                    result = ops[token](operand1, operand2)
                    stack.append(result)
            if len(stack) != 1:
                raise ValueError("Invalid expression")
            return stack[0]

        tokens = tokenize(expression)
        rpn_queue = shunting_yard(tokens)
        result = evaluate_rpn(rpn_queue)
        return result

    def evaluate(self, expression):
        return self.calculate(expression)
