class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mappings = {')':'(', ']':'[', '}':'{'}

        for c in s:
            if c not in mappings.keys():
                stack.append(c)
            else:
                if stack and stack[-1] == mappings.get(c):
                    stack.pop()
                else:
                    return False
        if len(stack) == 0:
            return True
        return False
