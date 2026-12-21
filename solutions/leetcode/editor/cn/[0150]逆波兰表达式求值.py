class Solution(object):
    def evalRPN(self, tokens):
        stack = []
        ops = {'+', '-', '*', '/'}
        for t in tokens:
            if t not in ops:
                stack.append(int(t))
            else:
                b = stack.pop()
                a = stack.pop()
                if t == '+':
                    stack.append(a + b)
                elif t == '-':
                    stack.append(a - b)
                elif t == '*':
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
        return stack[0]
