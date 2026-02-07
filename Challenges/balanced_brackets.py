import re

def is_balanced_brackets(s: str) -> bool:
    # keep only bracket characters using regex
    s = re.sub(r'[^\[\]\(\)\{\}]', '', s)

    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        else:  # closing bracket
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0


print("\nChallenge 9: Balanced Brackets")
print(is_balanced_brackets("([]{})"))  # True
print(is_balanced_brackets("([)]"))    # False
