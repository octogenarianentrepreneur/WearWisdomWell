"""Gift guide pages: titled in shoppers' own words, with plain facts agents and people can quote.
Each pick is (product slug, why it suits him). Built by build.py into /gifts/<slug>/."""

GIFT_PAGES = [
    {
        "slug": "funny-shirts-for-grandpa",
        "title": "Funny Shirts for Grandpa (the Dry Kind)",
        "seo_title": "Funny Shirts for Grandpa: Dry Humor Tees He'll Actually Wear",
        "desc": ("Funny shirts for grandpa with dry, understated humor: five tees from $22.99, "
                 "sizes S to 4XL, free US shipping at $35 and 30-day size exchanges."),
        "intro": ("Most funny shirts for grandpa are loud: a cartoon, a slogan about naps, a joke "
                  "about getting old. These are the other kind. The humor is dry, the type is quiet, "
                  "and the joke lands on the second look — which is how he tells them anyway."),
        "picks": [
            ("never-assume-donkey-tee", "Four words and a line drawing of a donkey. The oldest office joke there is, told without raising its voice."),
            ("old-and-wise-tee", "Read the big lines and it's a joke about being young and foolish. Read the small one and it's a thank-you."),
            ("with-all-due-respect-tee", "A courteous exit, set in type. For the grandpa who stopped needing to win arguments years ago."),
            ("duct-tape-cant-fix-stupid-tee", "Lettered in duct tape, for the man who has fixed nearly everything with it and knows the one exception."),
            ("leetspeak-anonymous-tee", "The definition of insanity, hidden in code. For the retired engineer who will read it instantly."),
        ],
    },
    {
        "slug": "faith-and-patriotic-shirts-for-grandpa",
        "title": "Faith and Patriotic Shirts for Grandpa That Aren't Loud",
        "seo_title": "Subtle Faith and Patriotic Shirts for Grandpa",
        "desc": ("Subtle faith and patriotic t-shirts for grandpa, not loud or flashy: six tees from $22.99 "
                 "from a small family shop, checkout on Etsy, free US shipping at $35."),
        "intro": ("Grandpa's faith and his love of country aren't things he argues about. They're just true. "
                  "These shirts say so the way he would: a date, a flag, a line of scripture in spirit, "
                  "set quietly enough that the people who share it notice, and nobody else is provoked."),
        "picks": [
            ("answer-to-one-tee", "What would Dad say, what would Jesus do, what would AI suggest — and the small line that settles who gets the last word."),
            ("old-and-wise-tee", "A laugh about his younger years, and a quiet thank-you to the One who kept him in one piece."),
            ("god-whisperer-tee", "For the grandpa who prays more than he talks."),
            ("liberty-legacy-1776-2026-tee", "Lady Liberty in vintage engraving, dated July IV, MDCCLXXVI. History, not politics."),
            ("united-since-1776-tee", "Fifty states, one flag and the motto Out of Many, One."),
            ("americas-250th-anniversary-tee", "A keepsake for 2026, the year the country turned 250 — a good share of which he remembers."),
        ],
    },
    {
        "slug": "big-and-tall-shirts-for-grandpa",
        "title": "Shirts for Grandpa in 3XL, 4XL and 5XL",
        "seo_title": "Big and Tall Gift Shirts for Grandpa: 3XL, 4XL and 5XL Tees",
        "desc": ("Understated gift tees for grandpa in big and tall sizes: twelve designs in 3XL and 4XL, "
                 "four in 5XL, with the price for every size and free 30-day size exchanges."),
        "intro": ("Plenty of shops stop at 2XL, or charge for the bigger sizes without saying so until checkout. "
                  "Here is every WearWisdomWell shirt that comes in 3XL and up, with the price for each size "
                  "written out. If the size turns out wrong, exchange it within 30 days."),
        "picks": "bigtall",  # built from the catalog: every shirt sold in 3XL or larger
    },
]

GIFT_PAGES.append({
    "slug": "what-size-shirt-for-grandpa",
    "title": "What Size Shirt to Buy Grandpa as a Gift",
    "seo_title": "What Size Shirt to Buy Grandpa as a Gift: A Plain Sizing Guide",
    "desc": ("How to choose grandpa's t-shirt size without asking him: measure a shirt he already wears, compare it with the chart, "
             "and exchange within 30 days if the guess is wrong. Sizes S to 5XL."),
    "intro": ("You want it to be a surprise, so you can't ask him. The good news: a t-shirt size is easy to work out from a shirt "
              "he already owns, and if the guess is off, the size can be exchanged within 30 days."),
    "picks": "sizing",
})

GIFT_HUB = {
    "title": "Gift Guides",
    "seo_title": "Gift Guides: Shirts for Grandpa, Dad and the Quiet Man",
    "desc": ("Gift guides from WearWisdomWell: understated shirts for grandpa, dad and the man who has everything, "
             "with prices, sizes, shipping and exchanges in plain words."),
    "intro": "Pick the one that sounds most like him. Every guide lists the price, sizes and shipping in plain words.",
    "also": [  # existing journal posts that are gift guides too
        "gifts-for-grandpa-who-has-everything",
        "funny-gifts-for-dad-dry-humor",
        "christmas-gifts-for-the-quiet-man",
    ],
}
