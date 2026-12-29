class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]
        res = 0

        for token in tokens:
            if token not in operators:
                stack.append(token)
            
            else:
                a = stack.pop()
                b = stack.pop()
                a, b = int(a), int(b)

                if token == "+":
                    stack.append(b + a)
                
                elif token == "-":
                    stack.append(b - a)

                elif token == "*":
                    stack.append(b * a)

                else:
                    stack.append(int(b / a))
                    
        res = int(stack.pop())
        return res