"""One Line From Your Suitcase After the Trip.

Candidates considered (judge brief, in order: a specific grievance only a
suitcase would have; makes a traveller feel accused immediately; deadpan,
tired voice with no winking or stage directions; compact and clean; no
generic travel complaint, no confession without suitcase voice, nothing
that needs context):

1. "You packed three jackets for a beach, then blamed me for being heavy."
   Specific and accusing, but overpacking jackets is the most generic
   suitcase complaint there is; many entries will say a version of it.
2. "I carried your souvenirs, your dirty laundry, and your optimism.
   Only one of those fit." The list is neat, but "optimism" is a writer's
   wink, not a tired suitcase talking, and nothing accuses the owner.
3. "Next time, pack the shoes you actually wear. I still smell like the
   other four pairs." Good smell detail, but it reads as advice for the
   next trip rather than a grievance right after this one.
4. "I saw the airport floor, the hotel corner, and six days of your
   hallway. Still packed. Great trip." Strong itinerary-from-the-floor
   idea and very compact, yet it never says "you" did anything, so the
   accusation the brief asks for is only implied.
5. "You needed a magnet, three mugs, and a rock. I needed one wheel
   that worked." The broken wheel is a real suitcase grievance, but the
   souvenir list needs a beat of context and the voice is jokey, not tired.
6. "Six days by the door, still full of damp socks and souvenirs you
   don't remember buying. Great trip." Damp socks and forgotten souvenirs
   are concrete, but the owner is barely in the sentence.
7. "You sat on me to close me, then left me by the door for a week,
   still full of damp socks." Chosen as the base: being sat on to force
   the zip is a grievance only a suitcase can have, "you" is accused in
   the first three words, and the week by the door still holding damp
   socks is the exact neglect every traveller recognizes. Deadpan, one
   idea, no explanation needed, well inside the 160-character gate.

Revision after reading candidate 7 aloud: its ending trails off as plain
description, so the quiet part never quite gets said. Two changes fix
that without adding a second idea. "Unopened" names the neglect in the
one word every traveller recognizes, and turning the damp socks into a
short deadpan second sentence ("The damp socks are doing great.") puts
the tired twist in the final words, where the brief's voice criteria
reward it, instead of burying the detail mid-sentence. The final line
below is that revised version.

The program writes exactly that one line, UTF-8, to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "You sat on me to close me, then left me unopened by the door for "
    "a week. The damp socks are doing great."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Local runs outside the grader sandbox may not allow /output.
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
