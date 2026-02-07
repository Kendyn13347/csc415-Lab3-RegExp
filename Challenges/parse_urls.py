import re

URL_RE = re.compile(
    r'(?P<protocol>https?://)'   # protocol including ://
    r'(?P<domain>[^/\s?]+)'      # domain
    r'(?P<path>/[^?\s]*)?'       # optional path
    r'(?:\?(?P<query>[^\s]+))?'  # optional query
)

def parse_url(url):
    match = URL_RE.search(url)
    if not match:
        return None

    return match.groupdict()


print("\nChallenge 4: URL Parsing")
url = "https://example.com/path?query=val"
print(parse_url(url))
