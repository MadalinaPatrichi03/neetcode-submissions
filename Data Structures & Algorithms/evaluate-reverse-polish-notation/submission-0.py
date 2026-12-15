class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
        for c in tokens:
            if c == "+":
                result.append(result.pop() + result.pop())
            elif c == "-":
                result.append(-result.pop() + result.pop())
            elif c == "*":
                result.append(result.pop() * result.pop())
            elif c == "/":
                result.append(int(1 / result.pop() * result.pop()))
            else:
                result.append(int(c))
        return result[0]