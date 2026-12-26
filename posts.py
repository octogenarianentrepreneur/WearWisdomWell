"""Blog posts. Body is simple HTML. {p:slug} expands to a product card link, {c:slug} to a collection link."""

POSTS = [
    {
        "slug": "gifts-for-grandpa-who-has-everything",
        "title": "Gifts for Grandpa Who Has Everything",
        "seo_title": "Gifts for Grandpa Who Has Everything",
        "desc": ("Gift ideas for grandpa and older men who have everything: understated tees on faith, "
                 "wisdom and dry wit, from a shop founded by an octogenarian."),
        "date": "2026-12-04",
        "image": "old-and-wise-tee-1.jpg",
        "body": """
<p>Ask Grandpa what he wants for Christmas and you'll get the same answer every year: nothing, he has everything he needs. He's probably right. After seventy or eighty years he has the tools, the recliner and more coffee mugs than cabinet space.</p>
<p>What he doesn't have much of is a shirt that sounds like him. Something that nods to what he believes, what he's learned and the dry sense of humor the grandkids are only starting to catch.</p>

<h2>Why we know this grandpa</h2>
<p>WearWisdomWell was founded by an octogenarian entrepreneur, after decades in farming, finance and real estate. Every design starts with the same question: what does this quietly communicate? So these aren't shirts that poke fun at getting older. They're shirts a man who has earned his opinions would actually choose for himself.</p>

<h2>For the grandpa whose faith runs deep</h2>
{p:old-and-wise-tee}
<p>"The reason I'm old and wise is because God protected me when I was young and foolish." Read the big lines and it's a joke. Read the small gold one and it's a thank-you. It fits the man who can laugh about what he did at nineteen, and knows Who kept him in one piece.</p>
{p:answer-to-one-tee}
<p>What would Dad say? What would Jesus do? What would AI suggest? Grandpa has heard all three, and the line beneath them settles who gets the last word. A thoughtful pick for the patriarch who still gives the best advice at the table.</p>

<h2>For the grandpa who has heard it all</h2>
{p:with-all-due-respect-tee}
<p>A courteous exit, set in type. For the man who outgrew the need to win every argument years ago and would rather spend his time with people who know his character.</p>
{p:know-more-than-i-say-tee}
<p>Three quiet lines for the grandfather who listens first, speaks last and notices more than anyone realizes.</p>

<h2>For the grandpa who loves his country</h2>
{p:united-since-1776-tee}
<p>Fifty states, one flag and the motto Out of Many, One. A keepsake from the year the country turned 250, for a man who remembers a good share of those years himself.</p>

<h2>Sizing and timing</h2>
<p>Most of these are printed on Comfort Colors 1717, a soft, relaxed cotton tee, in sizes S to 4XL. His usual size is the safe choice, and a wrong size can be exchanged within 30 days. Each shirt is made to order, so allow 3–5 business days before it ships and about a week in transit. Two shirts reach the $35 free-shipping line in the US: one for Grandpa, one for the son who's turning into him.</p>
<p>For more ideas, see our <a href="/blog/christmas-gifts-for-the-quiet-man/">Christmas gifts for the quiet man</a> or browse {c:reflective-faith}.</p>
<p class="sig">Wit for those wise enough to wear it.</p>
""",
    },
    {
        "slug": "christmas-gifts-for-the-quiet-man",
        "title": "Christmas Gifts for the Man Who Says Little",
        "seo_title": "Christmas Gifts for the Quiet Man: Understated Shirts He'll Wear",
        "desc": ("Christmas gift ideas for the quiet man in your life: understated tees on faith, "
                 "country and dry wit that he'll wear, not leave in a drawer."),
        "date": "2026-11-11",
        "image": "know-more-than-i-say-tee-1.jpg",
        "share_image": "og-gift-guide.jpg",  # 1200x630 social card (Facebook/Pinterest link previews)
        "body": """
<p>Every family has one. He doesn't make a list, he says he doesn't need anything, and when he opens a gift he nods, says thank you, and you never quite know whether he liked it. Then, six months later, you notice he's worn the same shirt to every cookout since.</p>
<p>That's the man this guide is for. He has opinions, and a dry sense of humor, and he'd never wear a loud slogan across his chest. What he will wear is something that sounds like him: a line he'd have said himself if he were the type to say it.</p>

<h2>What makes a gift land with a quiet man</h2>
<p>Three things, mostly. It has to be <strong>true to him</strong>, not a joke at his expense. It has to be <strong>understated</strong>, so he isn't turned into a walking billboard. And it has to be <strong>well made</strong>, because a man who has bought work boots for forty years can tell a cheap print from across the room.</p>
<p>Everything below is printed to order on soft, substantial cotton, most of it on garment-dyed Comfort Colors in deep, washed shades. The type is set small and clean. Nothing shouts.</p>

<h2>For the one who listens first and speaks last</h2>
{p:know-more-than-i-say-tee}
<p>Three stacked lines in cream and gold. The last one turns, gently, toward whoever is reading. It suits the man who is usually underestimated right up until the one sentence that settles the matter.</p>
{p:with-all-due-respect-tee}
<p>A courteous exit, set in type. For the one who has outgrown the need to win every argument and would simply rather spend his time with people who know his character.</p>

<h2>For the man of faith who doesn't preach</h2>
{p:old-and-wise-tee}
<p>Read the big lines and it's a joke about getting older. Read the small gold one and it's a thank-you. It says "foolish," as Proverbs would, so it's as comfortable in a church pew as at the hardware store.</p>
{p:answer-to-one-tee}
<p>Three questions most of us ask now — what would Dad say, what would Jesus do, what would AI suggest — and one line that settles who gets the final word. A fitting gift for a father, a grandfather or a pastor.</p>

<h2>For the one who loves his country without arguing about it</h2>
{p:liberty-legacy-1776-2026-tee}
<p>Lady Liberty drawn like an old engraving, dated July IV, MDCCLXXVI. A good keepsake from the year the country turned 250, for the veteran or the history reader.</p>
{p:united-since-1776-tee}
<p>Fifty states, one flag and the motto <em>Out of Many, One</em>. Patriotism that brings people together rather than sorting them.</p>

<h2>For the dry wit in the family</h2>
{p:never-assume-donkey-tee}
<p>A line-drawn donkey and two short lines. Anyone who has sat through a meeting built on a bad assumption gets it in about two seconds.</p>
{p:thomas-edison-quote-tee}
<p>"I have not failed. I've just found ten thousand ways that won't work." For the tinkerer, the engineer, or the man on his fourth try at a stubborn repair.</p>
{p:leetspeak-anonymous-tee}
<p>The famous line about insanity, hidden in code. Retired IT men read it instantly and grin.</p>

<h2>Sizing, timing and shipping</h2>
<p><strong>Sizing.</strong> Comfort Colors runs roomy and relaxed. If he's between sizes, his usual size is the safe choice; the measurements are on each shirt's page. If it doesn't fit, it can be exchanged for another size within 30 days.</p>
<p><strong>Timing.</strong> Each shirt is printed when you order it, so allow 3–5 business days before it ships, then about a week in transit with economy shipping. For a birthday, Father's Day or next Christmas, ordering about two weeks ahead leaves comfortable room.</p>
<p><strong>Shipping.</strong> Orders of $35 or more ship free in the US, which is two shirts. One for him, one for the brother or friend who shares his outlook.</p>
<p>Questions before you order? <a href="/contact/">Send us a message</a> — we usually reply within a day.</p>
<p class="sig">Wit for those wise enough to wear it.</p>
""",
    },
    {
        "slug": "quiet-patriotism-shirts",
        "title": "What Is Quiet Patriotism? Understated Shirts for People Who Love America",
        "seo_title": "What Is Quiet Patriotism? Understated Patriotic Shirts",
        "desc": "Quiet patriotism shows love of country without shouting. What it means, why it matters, and how to wear it.",
        "date": "2026-11-08",
        "modified": "2026-11-11",
        "image": "liberty-legacy-1776-2026-tee-1.jpg",
        "body": """
<p>Some people wave the flag loudly. Others show their love of country by showing up, voting, volunteering, coaching Little League and keeping their word. Quiet patriotism is the second kind: steady, understated and sure of itself.</p>
<p>It isn't a new idea. It's the patriotism of the farmer who flies a small flag on the barn and never mentions it, the veteran who doesn't tell war stories, and the grandmother who still writes the date out longhand on the Fourth of July.</p>

<h2>Quiet doesn't mean less</h2>
<p>A quiet patriot isn't less committed. If anything, the commitment runs deeper because it doesn't need an audience. He loves the country the way he loves his family: by turning up, every day, and not making speeches about it.</p>
<p>That kind of patriotism also has room in it. It can hold neighbors who vote differently, relatives who argue over Thanksgiving dinner, and fifty states that see the world fifty ways. The founders called that idea <em>e pluribus unum</em> — out of many, one — and put it on the Great Seal.</p>

<h2>Why subtle designs work</h2>
<p>A good patriotic shirt doesn't need slogans in all caps. A small flag motif, a date, or a line like "Out of Many, One" says plenty to anyone who is paying attention, and nothing to anyone looking for an argument.</p>
<p>Subtle designs also last. A shirt built around a joke from this year's news cycle looks dated by spring. A shirt built around 1776 will still read well in 2076.</p>

<h2>How to wear it</h2>
<ul>
<li><strong>Keep the design modest in size.</strong> A graphic that covers the whole chest reads as a statement; one sized to the upper chest reads as a conviction.</li>
<li><strong>Pick deep, washed colors.</strong> Navy, charcoal and blue spruce feel considered. Bright primary red, white and blue on white feels like a souvenir stand.</li>
<li><strong>Let the history do the talking.</strong> Dates, Roman numerals, the Statue of Liberty and the founding mottos carry weight because they belong to everyone.</li>
</ul>

<h2>Our Quiet Patriotism collection</h2>
{p:liberty-legacy-1776-2026-tee}
<p>The torch in vintage engraving style, dated July IV, MDCCLXXVI.</p>
{p:united-since-1776-tee}
<p>A fifty-states flag with the line "Out of Many, One."</p>
{p:americas-250th-anniversary-tee}
<p>A keepsake for the Sestercentennial, 1776–2026.</p>
{p:rosie-the-riveter-flag-tee}
<p>Rosie the Riveter, drawn like an old two-color poster, for the woman who didn't wait to be asked.</p>

<h2>Who it's for</h2>
<p>Veterans, history lovers, teachers, grandparents, and anyone who would rather be known for what they do than for what they post.</p>
<p>See the full {c:quiet-patriotism} collection.</p>
<p class="sig">Wit for those wise enough to wear it.</p>
""",
    },
    {
        "slug": "americas-250th-anniversary-gift-ideas",
        "title": "America's 250th Anniversary Gift Ideas: Shirts, Keepsakes and Traditions",
        "seo_title": "America's 250th Anniversary Gift Ideas (1776–2026)",
        "desc": "Gift ideas for the 1776–2026 Sestercentennial: commemorative tees, keepsakes and simple ways to mark the milestone with family.",
        "date": "2026-11-08",
        "modified": "2026-11-11",
        "image": "americas-250th-anniversary-tee-1.jpg",
        "body": """
<p>The United States turned 250 this year. The proper word for it is <em>Sestercentennial</em>, and it's a milestone no one alive will see again. The fireworks are behind us now, but a 250th keepsake still makes a fitting gift for anyone who cares about where the country came from.</p>

<h2>Gifts that will still mean something in 2076</h2>
<p>The best anniversary gifts are the ones that end up in a drawer of keepsakes rather than a donation bag. A few ideas that tend to last:</p>
<ul>
<li><strong>A commemorative shirt with the dates on it.</strong> Worn now, saved later, and a conversation piece when a grandchild finds it in fifty years.</li>
<li><strong>A history book for the family shelf.</strong> David McCullough's <em>1776</em> remains one of the most readable accounts of the year it all started.</li>
<li><strong>A framed copy of the Declaration.</strong> Inexpensive reproductions are easy to find, and reading it aloud on the Fourth is a tradition worth starting.</li>
<li><strong>A family letter to 2076.</strong> Have everyone write a page about this year, seal it, and mark it for the tricentennial.</li>
</ul>

<h2>Commemorative tees</h2>
{p:americas-250th-anniversary-tee}
<p>The Sestercentennial by name, with a map of the country and a row of stars. The plainest way to mark the year.</p>
{p:liberty-legacy-1776-2026-tee}
<p>Lady Liberty in vintage engraving style, dated July IV, MDCCLXXVI — a quieter nod to the founding for those who prefer an image to an announcement.</p>
{p:united-since-1776-tee}
<p>Fifty states and "Out of Many, One," for the American who believes the disagreements are part of the point.</p>

<h2>Traditions worth keeping after the anniversary</h2>
<p>Anniversaries are a good excuse to start something. Read the Declaration together on the Fourth. Visit a battlefield, a courthouse, or the oldest church in your county. Ask the oldest member of the family what the Bicentennial was like in 1976 — they'll remember, and you'll learn something.</p>

<h2>Ordering a gift</h2>
<p>Each shirt is printed when you order it, so allow 3–5 business days before it ships and about a week in transit. Orders of $35 or more ship free in the US. See the full {c:quiet-patriotism} collection.</p>
<p class="sig">Two hundred fifty years. Worth remembering.</p>
""",
    },
    {
        "slug": "funny-gifts-for-dad-dry-humor",
        "title": "Funny Gifts for Dad: Dry Humor Shirts He'll Actually Wear",
        "seo_title": "Funny Gifts for Dad: Dry Humor Shirts He'll Actually Wear",
        "desc": "Funny gifts for dad that are clever, not loud: dry-humor shirts for handymen, coworkers, engineers and retirees.",
        "date": "2026-11-08",
        "modified": "2026-11-11",
        "image": "never-assume-donkey-tee-1.jpg",
        "body": """
<p>Most funny shirts for dads are funny once. They get a laugh when he opens the box and then live in the bottom of a drawer, because he'd never actually wear something that loud in public.</p>
<p>Dry humor is different. It's the joke you only get on the second look, the one that sounds exactly like something he'd mutter under his breath. That's the kind of shirt he'll put on without being asked.</p>

<h2>What makes dry humor work on a shirt</h2>
<ul>
<li><strong>It's true.</strong> The best lines are observations he's already made himself, usually in the garage or in a meeting.</li>
<li><strong>It's at nobody's expense.</strong> No jabs at his wife, his age or his waistline. Those jokes wear thin fast.</li>
<li><strong>It's understated.</strong> Small type, deep colors, nothing in all caps. He gets to be in on the joke without announcing it.</li>
</ul>

<h2>For the handyman</h2>
{p:duct-tape-cant-fix-stupid-tee}
<p>Duct tape has fixed the dryer vent, the cooler lid and the truck's side mirror. It has exactly one known limit, spelled out here in strips of tape.</p>

<h2>For the office veteran</h2>
{p:never-assume-donkey-tee}
<p>A line-drawn donkey and two short lines of type. Anyone who has sat through a project built on a bad assumption gets it in about two seconds. Nobody else needs to.</p>

<h2>For the engineer or the IT man</h2>
{p:leetspeak-anonymous-tee}
<p>The old line about insanity — the same thing over and over, expecting a different result — set in leetspeak. To most people it's a pattern. To a programmer it's a sentence.</p>
{p:thomas-edison-quote-tee}
<p>"I have not failed. I've just found ten thousand ways that won't work." Encouragement for the tinkerer, without a pep talk.</p>

<h2>For the dad who says little and means it</h2>
{p:know-more-than-i-say-tee}
<p>Not a joke exactly, but it gets a knowing smile from anyone who has tried to win an argument with him.</p>

<h2>A note on fit and timing</h2>
<p>Most of these are printed on Comfort Colors 1717, which runs relaxed. His usual size is the safe choice. Each shirt is made to order, so allow 3–5 business days before it ships, then about a week in transit. Two shirts reach the $35 free-shipping line in the US.</p>
<p>See more in {c:understated-wit}.</p>
<p class="sig">Wit for those wise enough to wear it.</p>
""",
    },
]
