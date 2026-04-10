class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            "}": "{",
            "]": "[",
            ")": "("
        }
        stack = []
        for char in s:
            # If its a closing bracket
            if char in brackets: 
                if not stack:
                    return False
                # Get the matching opener
                expected_opener = brackets[char]
                opener = stack.pop()
                if (expected_opener != opener):
                    return False
            else:
                stack.append(char)
        if len(stack) == 0:
            return True
        else:
            return False
