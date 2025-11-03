class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()

    def top(self):
        if len(self.items) == 0:
            return None
        return self.items[-1]

    def empty(self):
        return len(self.items) == 0


def get_precedence(op):
    if op in ['+', '-']:
        return 1
    if op in ['*', '/']:
        return 2
    return 0


def infix_to_postfix(expression):
    stack = Stack()
    output = []

    # Remove extra quotes and clean the expression
    expression = expression.replace("'", "").replace('"', '')
    tokens = expression.split()

    for token in tokens:
        if token.replace('.', '').isdigit():
            output.append(token)
        elif token == '(':
            stack.push(token)
        elif token == ')':
            while not stack.empty() and stack.top() != '(':
                output.append(stack.pop())
            stack.pop()  # Remove the '('
        else:
            while (not stack.empty() and
                   get_precedence(stack.top()) >= get_precedence(token)):
                output.append(stack.pop())
            stack.push(token)

    while not stack.empty():
        output.append(stack.pop())

    return output


def calculate(a, b, op):
    a, b = float(a), float(b)
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise Exception("Cannot divide by zero")
        return a / b
    return 0


def evaluate_postfix(postfix):
    stack = Stack()

    for token in postfix:
        if token.replace('.', '').isdigit():
            stack.push(token)
        else:
            b = stack.pop()
            a = stack.pop()
            if a is None or b is None:
                raise Exception("Invalid expression")
            result = calculate(a, b, token)
            stack.push(str(result))

    final_result = stack.pop()
    if not stack.empty():
        raise Exception("Invalid expression")

    return final_result


def process_expression(expr):
    try:
        expr = expr.strip()
        if not expr:
            return "Empty expression"

        # Clean the expression from extra quotes
        clean_expr = expr.replace("'", "").replace('"', '')

        postfix = infix_to_postfix(clean_expr)
        result = evaluate_postfix(postfix)

        # Format result
        num_result = float(result)
        if num_result == int(num_result):
            return str(int(num_result))
        else:
            return f"{num_result:.2f}"

    except Exception as e:
        return f"Error: {str(e)}"


def main():
    print("Mathematical Expression Evaluator")
    print("==================================")

    try:
        # Read input file
        with open("input.txt", "r") as file:
            data = file.read().strip()

        print("Reading expressions from input.txt...")

        # Process expressions
        lines = data.split('\n')
        output_lines = []
        current_expr = []

        for line in lines:
            clean_line = line.strip()
            if clean_line == '---':
                if current_expr:
                    full_expr = ' '.join(current_expr)
                    result = process_expression(full_expr)
                    output_lines.append(f"{full_expr} = {result}")
                    current_expr = []
                output_lines.append('---')
            elif clean_line:
                current_expr.append(clean_line)

        # Process last expression if exists
        if current_expr:
            full_expr = ' '.join(current_expr)
            result = process_expression(full_expr)
            output_lines.append(f"{full_expr} = {result}")

        # Write output file
        with open("output.txt", "w") as file:
            for line in output_lines:
                file.write(line + '\n')

        print("Evaluation completed successfully!")
        print("Results written to output.txt")
        print("\nSummary:")
        print(f"- Expressions processed: {len([x for x in output_lines if '=' in x])}")
        print("- Check output.txt for detailed results")

    except FileNotFoundError:
        print("ERROR: input.txt file not found")
        print("Please create input.txt with your expressions")
    except Exception as e:
        print(f"ERROR: {e}")


if __name__ == "__main__":
    main()