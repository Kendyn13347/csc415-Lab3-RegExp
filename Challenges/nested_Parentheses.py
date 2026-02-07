import re

INNER_RE = re.compile(r'\(([^()]*)\)')

def extract_innermost(text):
    innermost = None

    while True:
        matches = INNER_RE.findall(text)
        if not matches:
            return innermost

        # the matches found in this pass are the current innermost ones
        for m in matches:
            if m != "":
                innermost = m

        # remove current innermost parentheses and continue
        text = INNER_RE.sub('', text)


print("\nChallenge 8: Nested Parentheses")
text = "outer(inner(more))"
print(extract_innermost(text))   # more
