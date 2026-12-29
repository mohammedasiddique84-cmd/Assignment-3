class ParenthesesValidator:

    def is_valid(self, s: str) -> bool:

        stack = []

        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:

            if char in pairs:
                if not stack or stack.pop() != pairs[char]:
                    return False

            else:
                stack.append(char)

        return len(stack) == 0


validator = ParenthesesValidator()

print(validator.is_valid("()"))
print(validator.is_valid("()[]{}"))
print(validator.is_valid("(]"))
print(validator.is_valid("([)]"))
print(validator.is_valid("{[]}"))