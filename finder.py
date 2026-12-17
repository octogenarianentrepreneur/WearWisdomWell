"""Find his shirt: questions and match table (approved by Wendell, Dec 16 2026)."""

WHO = [  # (key, button label, results heading)
    ("dad", "Dad", "For Dad, three that fit."),
    ("grandpa", "Grandpa", "For Grandpa, three that fit."),
    ("husband", "Husband", "For your husband, three that fit."),
    ("friend", "A friend", "For a friend, three that fit."),
    ("myself", "Myself", "For you, three that fit."),
    ("her", "For her", "For her, three that fit."),
]

HOLDS = [
    ("faith", "Faith"),
    ("country", "Country"),
    ("wisdom", "Hard-won wisdom"),
    ("laugh", "A good laugh"),
]

HUMOR = [
    ("dry", "Dry"),
    ("plain", "Plain-spoken"),
    ("clever", "Clever"),
]

# MATCH[holds][humor] = first, second, third
MATCH = {
    "faith": {
        "dry": ["old-and-wise-tee", "answer-to-one-tee", "god-whisperer-tee"],
        "plain": ["answer-to-one-tee", "god-whisperer-tee", "old-and-wise-tee"],
        "clever": ["answer-to-one-tee", "old-and-wise-tee", "know-more-than-i-say-tee"],
    },
    "country": {
        "dry": ["liberty-legacy-1776-2026-tee", "united-since-1776-tee", "americas-250th-anniversary-tee"],
        "plain": ["united-since-1776-tee", "americas-250th-anniversary-tee", "liberty-legacy-1776-2026-tee"],
        "clever": ["liberty-legacy-1776-2026-tee", "united-since-1776-tee", "americas-250th-anniversary-tee"],
    },
    "wisdom": {
        "dry": ["know-more-than-i-say-tee", "with-all-due-respect-tee", "old-and-wise-tee"],
        "plain": ["thomas-edison-quote-tee", "know-more-than-i-say-tee", "old-and-wise-tee"],
        "clever": ["leetspeak-anonymous-tee", "thomas-edison-quote-tee", "know-more-than-i-say-tee"],
    },
    "laugh": {
        "dry": ["never-assume-donkey-tee", "duct-tape-cant-fix-stupid-tee", "with-all-due-respect-tee"],
        "plain": ["duct-tape-cant-fix-stupid-tee", "never-assume-donkey-tee", "old-and-wise-tee"],
        "clever": ["leetspeak-anonymous-tee", "never-assume-donkey-tee", "duct-tape-cant-fix-stupid-tee"],
    },
}

# Who-for rules, applied after the table:
#   grandpa -> Old and Wise is always one of the three (takes the third spot if missing)
#   her     -> Be a Rosie comes first, followed by the table's first two
WHO_RULES = {
    "grandpa": {"include": "old-and-wise-tee"},
    "her": {"first": "rosie-the-riveter-flag-tee"},
}


def pick(who, holds, humor):
    """Python twin of the page's JavaScript, used by the build to test every combination."""
    out = list(MATCH[holds][humor])
    rule = WHO_RULES.get(who, {})
    if "include" in rule and rule["include"] not in out:
        out[2] = rule["include"]
    if "first" in rule:
        out = [rule["first"]] + [s for s in out if s != rule["first"]][:2]
    return out
