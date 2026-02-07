import re

DATE_RE = re.compile(
    r'\b(\d{2})/(\d{2})/(\d{4})\b'   # DD/MM/YYYY
    r'|' 
    r'\b(\d{2})-(\d{2})-(\d{4})\b'   # MM-DD-YYYY
)

def extract_dates(text):
    results = []

    for match in DATE_RE.findall(text):
        if match[0]:  # slash format matched
            results.append((match[0], match[1], match[2]))
        else:          # dash format matched
            results.append((match[3], match[4], match[5]))

    return results


print("\nChallenge 2: Dates")
text = "Meeting on 12/25/2023 and 01-01-2024"
print(extract_dates(text))
