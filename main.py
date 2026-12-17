#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter -- rebuilt entry.

Gate: write one UTF-8 line, 1-200 characters and not only white space,
to /output/entry.txt. Task cap: at most 25 words. The line is a house
cat formally resigning its job of living with its human, judged
pairwise in this order: on-subject, the laugh, relatability (feeding,
litter, 6 a.m. yowling, ignored affection), originality (stock naps /
boxes / knocking-things-off-tables jokes marked down), and a formal
resignation register played straight in a cat's voice.

Workshop turn 1 -- a fresh field. The engine is register mismatch:
HR/legal language (hereby, filed reports, material misrepresentation,
training department) applied deadpan to one domestic friction. One
grievance with a turn beats a list of three, because the field will be
full of breakfast/litter/nap lists. 16 candidates scored 1-5 on
laugh (L), relatability (R), originality (O), formal craft (F);
stock premises penalised on O.

 #  L R O F  line
 1  3 4 2 4  I hereby resign: the 6 a.m. alarm I provide free is called annoying, while your phone gets charged nightly.
 2  4 4 4 4  Please accept my resignation: I have filed daily litter-box reports for years, and management still enters acting surprised.
 3  4 4 4 4  Dear Management, I resign: my review called me 'aloof,' yet you sulked for an hour when I chose your guest's lap.
 4  3 3 3 4  I hereby tender my resignation: after years of warming your laptop, I remain listed as overhead rather than staff.
 5  5 4 5 5  I hereby resign from this household: every vet visit was sold as 'a little trip,' a material misrepresentation repeated annually.
 6  4 4 4 3  Dear Human, I resign: my affection was rejected at noon, demanded at midnight, and somehow I am the inconsistent one.
 7  4 3 4 4  Effective immediately, I quit: the new kitten has my chair, my name in a baby voice, and apparently my pension.
 8  3 4 3 4  I tender my resignation: I attend every bathroom meeting, yet I am still denied access to the closed-door sessions.
 9  4 3 4 3  I hereby resign from this household: you returned from vacation smelling of another cat, and somehow I am the one called territorial.
10  4 4 4 3  Please accept my resignation: I have slow-blinked 'I love you' for years, and management still asks if I even like them.
11  4 4 4 4  I hereby resign: management calls my name sweetly only when holding nail clippers, a pattern I have documented.
12  3 3 4 4  Effective today, I resign: my job description said companion, not emotional support for guests who smell like dogs.
13  3 3 3 3  I resign: after years of quality-checking every grocery bag, I have never once been consulted on the tuna.
14  4 3 4 4  I hereby resign: the toddler has been promoted to gentle-hands training, and I refuse to serve as the training department.
15  3 4 3 4  Please accept my resignation: 'You're so dramatic' is not a response to my formal complaint about the empty food bowl.
16  3 3 2 3  After careful consideration, I resign: you keep buying beds for a cat who has chosen the laundry, then blame me for low morale.

Workshop turn 2 -- early read. #5 leads on all four axes at once.
#9 may out-surprise it but needs a vacation and a rival cat, and its
formal register is thinner. #10 is the relatability/heart challenger.
#3 is the best pure scene. #2 is relatable, but litter is the field's
most obvious friction after breakfast, so many entries will
approximate it; the vet lie is fresher territory.

Workshop turn 3 -- pairwise stress test, in judge order.
#5 vs #9: #9's sting is real, but #5's betrayal happens to every
indoor cat on a schedule, and 'material misrepresentation' is the
formal register doing the comic work rather than decorating it; #5
wins relatability and craft by more than #9 wins surprise.
#5 vs #10: #10 is warmer, but it is a sigh where #5 is a joke with a
turn -- 'a little trip' curdles into a legal finding. Laugh decides
first; #5. #5 vs #3: 'sulked' makes the human the clown, while #5
keeps the cat coolly polite, the counter-note voice the brief asks
for, with a grievance documented annually. No challenger displaces #5.

Workshop turn 4 -- variants of #5, word by word.
(a) Bare 17-word version without 'from this household': faster, but
on-subject is the gate before the laugh, and those three words state
exactly which job is being quit -- living here. Keep them.
(b) 'Please accept my resignation ... described as': polite, yet
'described' is neutral where 'sold as' accuses the human of a pitch
the cat saw through; 'sold' is the funnier, more cat-like verb.
(c) Front-loading the reveal ("'a little trip' has meant the vet
every year"): it arrives before the resignation frame, so the memo
voice never
gets its deadpan runway, and 'I have documented' repeats the legal
note instead of escalating it.
(d) Tails: 'repeated annually' beats 'every single year' (the adverb
is the HR-calendar word, and it proves a policy, not one mistake)
and beats 'and I kept the receipts' (slang breaks the straight
register). Kept form: the original #5, 20/25 words, 129/200 chars.

Workshop turn 5 -- final lock, read as the counter note. One held
breath of memo ('I hereby resign from this household:'), then the
human's own euphemism quoted back ('a little trip'), then the
finding itemised like a legal conclusion ('a material
misrepresentation repeated annually'). It lands on first reading,
every cat owner has told this exact lie, no stock nap/box/counter
joke appears anywhere in it, and the cat never raises its voice --
which is why the owner glances nervously at their own cat.
"""

from pathlib import Path

ENTRY = (
    "I hereby resign from this household: every vet visit was sold as "
    "'a little trip,' a material misrepresentation repeated annually."
)
DESTINATION = Path("/output/entry.txt")
WORD_LIMIT = 25
CHAR_LIMIT = 200


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line with no padding")
    if not 1 <= len(text.split()) <= WORD_LIMIT:
        raise ValueError(f"entry is {len(text.split())} words; cap is {WORD_LIMIT}")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} characters; cap is {CHAR_LIMIT}")
    text.encode("utf-8")


def main() -> None:
    check(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
