import re

TAG_RE = re.compile(r'<[^>]+>')

def remove_html_tags(text):
    # replace HTML tags with nothing
    return TAG_RE.sub('', text)


print("\nChallenge 5: HTML Tags")
text = "<p>Hello <b>World</b></p>"
print(remove_html_tags(text))  # Hello World
