class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        def op(a, b, op):
            match (op):
                case '+': 
                    return a + b
                case '-': 
                    return a - b
                case '*': 
                    return a * b
                case '/': 
                    return int(a / b)

        for t in tokens:
            if t in ['+', '-', '*', '/']:
                b = stack.pop()
                a = stack.pop()
                stack.append(op(a, b, t))
            else:
                stack.append(int(t))

        return stack[0]