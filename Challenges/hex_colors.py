import re

HEX_RE = re.compile(r'(?i)\b#?([0-9a-f]{3}|[0-9a-f]{6})\b')

def match_hex_colors(text):
    # findall returns only the captured group (without #)
    return HEX_RE.findall(text)


print("\nChallenge 3: Hex Colors")
text = "#FF00AA #F0A #GGGGGG"
print(match_hex_colors(text))
