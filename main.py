#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Gate (from the fresh kit RULES.txt): a program in its own repository
(main.py) writes one UTF-8 text of 1 to 200 characters, not only white
space, to /output/entry.txt. The task itself caps the line at 25 words:
a house cat formally resigns its job of living with its human, like a
note left on the kitchen counter. A judge compares lines two at a time:
on-subject first, then the laugh, relatability (feeding, litter,
6 a.m. yowling, ignored affection), originality (stock naps / boxes /
knocking-things-off-tables jokes are explicitly marked down), and the
craft of a formal resignation register played straight in a cat's voice.

Workshop turn 1 -- register vs grievance. The comedy engine is a
mismatch: HR language (hereby, effective immediately, corrective
action, constructive dismissal, years of service) applied deadpan to
domestic cat frictions. Pure grievance lists ("late breakfast, dirty
litter, no chin scratches") are what most of the field will submit, so
they are penalised: one grievance, framed as an employment term, with
a turn at the end beats three grievances listed flat.

14 candidates, scored 1-5 on humor (H), originality (O),
formality-contrast (F) and brevity (B). Stock cat jokes penalised on O.

 #  H O F B  line
 1  3 1 3 4  I quit: not enough naps, too many closed doors, and the box was better. (stock trio)
 2  4 3 5 4  I hereby resign, effective breakfast: my bowl was half-empty, management was notified by screaming, and no corrective action was taken.
 3  4 4 5 4  Dear Management, I resign: my contract promised a warm lap, but you keep standing up without filing the required two-week notice.
 4  5 5 5 4  After nine years, I hereby resign: 'pspsps' is not a salary, a benefits package, or an acceptable form of address.
 5  4 4 4 4  I resign effective immediately: the vacuum has been promoted over me, and I will not spend another day reporting to it.
 6  4 3 5 5  Effective today, I quit: you moved my litter box six inches, an unannounced relocation that constitutes constructive dismissal.
 7  4 4 4 4  I hereby tender my resignation, having discovered the red dot was never a promotion, merely unpaid overtime.
 8  3 3 4 4  I resign because every closed door here is a meeting I was not invited to, and I know you are eating cheese in there.
 9  4 3 4 4  After careful consideration, I resign: you praise the dog for sitting, while my career of ignoring you goes unrecognised.
10  4 4 5 4  Effective immediately, I resign: for nine years I have supervised this household unpaid, and you still introduce me as 'the pet.'
11  3 3 4 4  Dear Human, I quit: my affection is available exclusively at 3 a.m., and management keeps rejecting every scheduled meeting.
12  4 3 4 4  I resign: you call my name only for crimes, yet expect loyalty during thunderstorms and nail trims.
13  4 4 4 4  After seven years of service, I resign: the baby has received my bedroom, my schedule, and apparently my job title.
14  3 2 4 4  Please accept my resignation: I was hired to be adored, yet my 6 a.m. performance reviews are met with a closed bedroom door.

Provisional winner: #4, with #2 and #3 as the serious challengers.
#2 is the most relatable (feeding + screaming is the brief's home
turf) but half-empty-bowl is a well-worn cat meme and the field will
be full of breakfast grievances. #3's two-week-notice flip is the most
resignation-specific joke, but its setup (a promised lap) is softer.
#4 is the only candidate whose punch word could only come from a cat
household and nowhere else in the language.

Workshop turn 2 -- variants of #4, and its one risk. The risk is
criterion 1: "resign" plus "pspsps" implies a cat employed by a human,
but nothing says the job is living in the house. Variants tested:
 (a) bare: "I hereby resign: 'pspsps' is not a salary, a benefits
     package, or an acceptable form of address." (17 words; fastest
     punch, but no tenure, no household, reads as a slogan)
 (b) compressed list: "...'pspsps' is neither salary, benefits, nor
     an acceptable form of address." (tighter, but "a benefits
     package" is funnier than "benefits" -- the corporate noun phrase
     is the joke, and each article gives the list its deadpan timing)
 (c) name grievance: "After nine years of service, I resign:
     management still summons me with 'pspsps' instead of my name."
     (relatable, but one beat instead of three, and cats ignoring
     their name is a stock observation)
 (d) anchored: "After nine years in this household, I hereby resign:
     'pspsps' is not a salary, a benefits package, or an acceptable
     form of address." (23 words; the preamble now states the job --
     nine years living in this household -- before the colon turns)
(d) wins: it spends three extra words buying criterion-1 safety and a
longer formal runway, which makes the quoted 'pspsps' land harder.

Workshop turn 3 -- challenger stress test, pairwise-skim style.
#2 refined with the brief's 6 a.m. friction ("...notified by screaming
at 6 a.m., and no corrective action followed") is the relatability
champion, but it is also the line the field will approximate most
often: breakfast + bowl + yowling is the obvious first idea, so in a
blind field it wins its pairs by less. #3 (lap / two-week notice) has
the cleverest resignation mechanics, yet the laugh needs the reader
to connect standing-up with notice periods -- a half-second delay the
winner does not have. #10 ("supervised this household unpaid... 'the
pet'") is the closest in voice, but "the pet" is a smaller sting than
a three-item list that escalates salary -> benefits package -> form
of address, each item more formal and more absurd than the last.
The winner also smuggles in a quiet second joke: nine years echoes
nine lives without ever saying so, which rewards the deadpan-editor
judge without costing a word. No challenger displaces it.

Workshop turn 4 -- word-level audit of the tail. Two rival endings:
 "...or a name." (19 words total; the shortest sting, but plain --
 it trades the formal-register craft the brief rewards for brevity
 the brief explicitly does not) and "...or how you address a senior
 employee." (24 words; "senior employee" is a good joke, but the tail
 sprawls and the direct "you" breaks the memo voice). The kept ending,
 "or an acceptable form of address", is the most formal phrase in the
 line placed exactly where the absurdity peaks, and "acceptable" does
 quiet work: the cat is not even demanding respect, merely a minimally
 acceptable standard, which is the most cat sentence imaginable.
 "Hereby" stays (the single most resignation-letter word available);
 "effective immediately" was cut because stacking two formal markers
 before the colon delays the turn. ASCII quotes around 'pspsps' keep
 the byte count honest and the sound instantly readable.

Workshop turn 5 -- final lock, read as the counter note. Read aloud,
the line is one held breath of pure memo ("After nine years in this
household, I hereby resign:") followed by the smallest possible act
of feline contempt, quoted verbatim, then itemised like an HR
finding. It needs no explanation, it is true of every cat household
(the owner reading it has said "pspsps" today), and no stock joke --
no naps, no boxes, no knocked-over glass -- appears anywhere in it.
Final: 23 of 25 words, 132 of 200 characters, one line.
"""

import os
from pathlib import Path

LINE = (
    "After nine years in this household, I hereby resign: 'pspsps' "
    "is not a salary, a benefits package, or an acceptable form of address."
)

MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing whitespace to waste the cap"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    words = LINE.split()
    assert 1 <= len(words) <= MAX_WORDS, f"entry is {len(words)} words, cap is {MAX_WORDS}"
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    LINE.encode("utf-8")  # gate requires UTF-8 text; fail here, not at scoring
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
