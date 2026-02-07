import re

DUP_RE = re.compile(r'(?i)\b(\w+)\s+\1\b')

def find_duplicated_words(text):
    # findall returns only the captured word
    return [word.lower() for word in DUP_RE.findall(text)]


print("\nChallenge 7: Duplicated Words")
text = "This is is a test test case"
print(find_duplicated_words(text))  # ['is', 'test']
