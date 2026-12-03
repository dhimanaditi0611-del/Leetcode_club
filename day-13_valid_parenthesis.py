class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        if not s:
            return True
        for char in s:
            if char in '({[':
                stack.append(char)
            else:
                if not stack:
                    return False
                top = stack[-1]
                if (char == ')' and top != '(') or \
                    (char == ']' and top != '[') or \
                    (char == '}' and top != '{'):
                    return False
                stack.pop()

        return not stack
        