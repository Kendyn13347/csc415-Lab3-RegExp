import re

IPV4_RE = re.compile(r'^(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}$')

def is_valid_ipv4(s: str) -> bool:
    return IPV4_RE.fullmatch(s) is not None

# quick tests
tests = ["192.168.1.1", "256.0.0.1", "192.168.1", "0.0.0.0", "255.255.255.255"]
for t in tests:
    print(t, "=>", is_valid_ipv4(t))
