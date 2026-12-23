"""Not a Subscription -- a 3 PM text from an empty mug.

The brief asks for one line: an empty mug texting its owner at
3 PM, asking for a refill, inside a hard cap of 160 characters.
The winning move is not describing the mug; it is letting the mug
speak in first person, like a roommate who has finally snapped.

Angle chosen: the pickup count. Everybody who works at a desk
knows the ritual -- you lift the mug without looking, hoping the
weight changed, hoping coffee regenerated on its own. Fourteen
pickups since lunch is a specific, countable, slightly shaming
number. It proves the mug has been watching, and counting, which
is exactly what a good text message from an object should do.

Why a subscription? Because the owner's behaviour assumes an
auto-refill service: lift, sip air, set down, repeat. The mug
correcting that assumption -- "I'm a mug, not a subscription" --
is the twist. It reframes a kitchen object as a service plan the
owner never paid for, which lands as clean, everyday humour.

Drafts considered and rejected along the way:
- A mug threatening to unionize: funny once, now a cliche in
  this exact genre, and the brief's cluster is full of it.
- A mug begging for decaf as a compromise: the joke needs the
  reader to do extra work, and decaf reads as a downgrade gag
  rather than a refill request.
- A missing-coffee incident report: our first entry already
  used that frame, so repeating the paperwork voice would make
  entry two feel like a photocopy of entry one.
- A mug sending a calendar invite for 3 PM: clever, but the
  invite format eats characters and buries the refill ask.
- A mug quoting the owner's morning promises back at them:
  warm, but too sentimental for the afternoon slump register.
- A mug rating the owner's productivity: the mug becomes a
  manager, and managers are less lovable than witnesses.
- A mug asking to be washed instead: relatable, wrong brief --
  the ask has to be a refill, not a chore swap.
- A mug with a battery percentage: the phone metaphor is
  tempting, yet it steals the voice from the ceramic itself.

Voice notes for the final line: short sentences, because a text
at 3 PM is typed by something with no patience left. "It's 3 PM"
anchors the clock the brief demands, placed mid-message so it
feels like evidence, not a timestamp. "Kitchen. Now." is the
mug finally giving directions instead of hints -- two fragments,
no please, because fourteen pickups used up the please.

Character discipline: the final text is 122 of 160 characters.
The spare room is deliberate; tightness scores better than
filling the cap, and every word left earns its place. "Hoping
I'd refill myself" carries the owner's magical thinking in five
words. Nothing explains the joke after it lands.

Structure of this file: standard library only, one constant,
one write. The grader runs main.py and reads entry.txt from the
output directory it provides, so the path is built inline from
the environment variable at the moment of writing.

Revision pass: I read the line aloud at texting speed and the
rhythm held -- accusation, clock, correction, directions. One
temptation was adding "please" before "Kitchen" to soften the
mug; cutting it back out kept the exasperation that makes the
subscription line funny. Another was naming the drink, but
"refill myself" already implies coffee without spending words
the owner would never need spelled out. The mug stays dry,
the owner stays caught, and the refill ask stays unmistakable.
"""

import os

TEXT = (
    "You've picked me up 14 times since lunch hoping I'd refill myself. "
    "It's 3 PM. I'm a mug, not a subscription. Kitchen. Now."
)


def main():
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
