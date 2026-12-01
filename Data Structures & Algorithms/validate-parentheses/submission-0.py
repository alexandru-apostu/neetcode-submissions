class Solution:
    def isValid(self, s:str)->bool:
        stack = []
        i = 0
        while i < len(s):
            if s[i] == '{' or s[i] == '[' or s[i] == '(':
                stack.append(s[i])
            if s[i] == '}' or s[i] == ']' or s[i] == ')':
                if len(stack) == 0:
                    return False
                k = stack.pop()
                if k + s[i] != "[]" and k + s[i] != "{}" and k+s[i] != "()":
                    return False
            i += 1
        return len(stack) == 0