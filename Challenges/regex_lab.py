#Kendyn Fredieu

from IPv4_Address import is_valid_ipv4
from extract_dates import extract_dates
from hex_colors import match_hex_colors
from parse_urls import parse_url
from remove_tags import remove_html_tags
from validate_password import is_valid_password
from find_duplicates import find_duplicated_words
from nested_Parentheses import extract_innermost
from balanced_brackets import is_balanced_brackets
from calculator_parser import tokenize_calc

def run_tests():
    print("Challenge 1: IPv4")
    print(is_valid_ipv4("192.168.1.1"))
    print(is_valid_ipv4("256.0.0.1"))   
    print(is_valid_ipv4("192.168.1.256")) # False (Additional: Out of range)

    print("\nChallenge 2: Dates")
    text = "Meeting on 12/25/2023 and 01-01-2024"
    print(extract_dates(text)) # 
    print(extract_dates("No dates here 99/99/999")) # [] (Additional: Invalid format/no match)

    print("\nChallenge 3: Hex Colors")
    text = "#FF00AA #F0A #GGGGGG"
    print(match_hex_colors(text)) 
    print(match_hex_colors("Color is #1234567")) # [] (Additional: Too long)

    print("\nChallenge 4: URL Parsing")
    url = "https://example.com/path?query=val"
    print(parse_url(url)) 
    print(parse_url("ftp://invalid.com")) # None (Additional: Unsupported protocol)

    print("\nChallenge 5: HTML Tags")
    text = "<p>Hello <b>World</b></p>"
    print(remove_html_tags(text)) 
    print(remove_html_tags("No tags here")) # No tags here (Additional: Plain text)

    print("\nChallenge 6: Password")
    print(is_valid_password("Passw0rd!"))
    print(is_valid_password("password")) 
    print(is_valid_password("Ab1!")) # False (Additional: Too short)

    print("\nChallenge 7: Duplicated Words")
    text = "This is is a test test case"
    print(find_duplicated_words(text))
    print(find_duplicated_words("No duplicates here")) # [] (Additional: Clean sentence)

    print("\nChallenge 8: Nested Parentheses")
    text = "outer(inner(more))"
    print(extract_innermost(text))
    print(extract_innermost("no parentheses")) # None (Additional: No match)

    print("\nChallenge 9: Balanced Brackets")
    print(is_balanced_brackets("([{}])")) 
    print(is_balanced_brackets("([)]")) 
    print(is_balanced_brackets("")) # True (Additional: Empty string is balanced)

    print("\nChallenge 10: Calculator Tokens")
    expr = "2 + 3 * (4 - 1)"
    print(tokenize_calc(expr))
    print(tokenize_calc("100 / 5")) # ['100', '/', '5'] (Additional: Simple division)


if __name__ == "__main__":
    run_tests()