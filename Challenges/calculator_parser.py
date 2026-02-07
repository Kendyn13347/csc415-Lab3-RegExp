import re

TOKEN_RE = re.compile(r'\d+|[()+\-*/]')

def tokenize_calc(expr: str):
    # finds numbers OR single-char operators/parentheses; spaces are ignored
    return TOKEN_RE.findall(expr)


print("\nChallenge 10: Calculator Tokens")
expr = "2 + 3 * (4 - 1)"
print(tokenize_calc(expr))  # ['2', '+', '3', '*', '(', '4', '-', '1', ')']
