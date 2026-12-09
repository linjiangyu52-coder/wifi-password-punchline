"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
The gate wants 1-140 UTF-8 characters, a single line, not only whitespace.
"""

import hashlib
import os
import sys

JOKE = (
    "We hid the Wi-Fi password on a sticky note under the router, "
    "where no thief will ever find it \u2014 mostly because we can't either."
)

MAX_CHARS = 140
# Words that keep the punchline on topic: the network, the router, the login.
TOPIC_WORDS = ("wi-fi", "wifi", "password", "router", "network")


def check_length(line):
    """The gate allows 1-140 characters, not only white space."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if line != stripped:
        raise ValueError("entry must not be padded with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return len(line)


def check_single_line(line):
    """One line: no newline, no carriage return, no doubled spaces."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry has a doubled space; every word must earn its place")
    return True


def check_wifi_voice(line):
    """The punchline must turn on Wi-Fi passwords, not on a generic joke."""
    lowered = line.lower()
    if not any(word in lowered for word in TOPIC_WORDS):
        raise ValueError("entry never names the Wi-Fi password, router or network")
    return True


def main():
    length = check_length(JOKE)
    check_single_line(JOKE)
    check_wifi_voice(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    digest = hashlib.md5(JOKE.encode("utf-8")).hexdigest()
    print("wrote %d chars to /output/entry.txt (md5 %s)" % (length, digest))
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
