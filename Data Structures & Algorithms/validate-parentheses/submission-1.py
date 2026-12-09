class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        mapping = { '(': ')', '{': '}', '[': ']' }

        for c in s:
            if c in mapping.keys():
                stack.append(c)
            elif stack and mapping[stack[-1]] == c:
                stack = stack[:-1]
            else:
                return False

        return len(stack) == 0 