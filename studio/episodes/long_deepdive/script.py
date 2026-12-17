"""LONG Deep Dive: Animals That Swallow the Impossible (16:9, about 5 min). Night tour of the 'Hall of Impossible Gulps'.
Voice is recorded chapter by chapter (ch0..ch7 sub-folders, made by tools/long_chapters.py from this file).
Lines: (id, text, delivery note). Every claim is in SOURCES.md."""
TITLE = "Animals That Swallow the Impossible 😳 (5 Gulps Explained)"
FORMAT = "Long-form museum night tour: six exhibits (chapters), cold open, outro question"

# id, chapter-card title (short English label, on screen), card number, lines
CHAPTERS = [
 ("ch0", "", "", [
  ("C1", "This little fish just swallowed a fish four times its length.", "Hushed wonder, as if you just spotted it in the dark."),
  ("C2", "Tonight: six animals that swallow the impossible.", "Warm welcome, a small smile."),
  ("C3", "And the last one makes its own heart grow.", "A teasing, quiet promise."),
 ]),
 ("ch1", "THE NET", "1", [
  ("P1", "Exhibit one. A brown pelican, sixty feet up, spots a fish.", "Setting the scene, relaxed."),
  ("P2", "It folds its wings and drops like an arrow.", "A little faster, following the dive."),
  ("P3", "Air sacs under its skin cushion the crash.", "Matter-of-fact, impressed."),
  ("P4", "Splash! The pouch scoops up the fish, and a lot of seawater.", "Playful on 'Splash', amused at the end."),
  ("P5", "Up to three gallons. That's three times what its stomach holds.", "Lightly amazed."),
  ("P6", "So before it can swallow, it has to drain.", "Explaining, calm."),
  ("P7", "It tips its bill down and lets the water pour out.", "Gentle, slow."),
  ("P8", "And that's when a gull lands right on its head, hoping to steal the fish.", "Amused disbelief."),
  ("P9", "Too late. Head back, fish goes in head first, and gulp. No chewing at all.", "Satisfied, soft 'gulp'."),
 ]),
 ("ch2", "THE EYEBALL", "2", [
  ("F1", "Exhibit two. A frog, a cricket, and a very fast tongue.", "Curious, inviting."),
  ("F2", "It strikes in less than a tenth of a second, about five times faster than you can blink.", "Quick, delighted."),
  ("F3", "The tongue is ten times softer than yours, so it wraps right around the bug.", "Fond, explaining."),
  ("F4", "And the spit turns runny on impact, then thick and sticky.", "A small laugh in the voice."),
  ("F5", "But frogs don't chew. So how do they push dinner down?", "A real question, lifting."),
  ("F6", "Watch the eyes.", "Quiet, leaning in."),
  ("F7", "They sink down into the head, and press the food toward the throat.", "Slow, fascinated."),
  ("F8", "When scientists stopped the eyes from helping, frogs needed almost seventy-five percent more swallows per cricket.", "Clear, steady with the number."),
  ("F9", "So that blink at dinner? It's a swallow.", "Warm punchline."),
 ]),
 ("ch3", "THE STOMACH", "3", [
  ("S1", "Exhibit three. A sea star, and a clam that has locked itself shut.", "Hushed, a little tense."),
  ("S2", "No teeth, no claws. Just hundreds of tiny tube feet.", "Measured."),
  ("S3", "Here's something strange: a sea star has no blood. It pumps seawater through its body to work those feet.", "Genuinely surprised."),
  ("S4", "It grabs the shell, and pulls, and keeps on pulling.", "Patient, stretching it out a touch."),
  ("S5", "Slowly, the clam's muscle gets tired, and the shell opens just a crack.", "Quiet build."),
  ("S6", "About a millimetre. That's all it needs.", "Hushed, impressed."),
  ("S7", "Because the sea star pushes its own stomach out of its mouth, and slides it inside the shell.", "The reveal, calm and clear."),
  ("S8", "It digests the clam right there, inside the clam's own shell.", "Wry."),
  ("S9", "Then the stomach slides back in, and all that's left is an empty shell.", "Soft, final."),
 ]),
 ("ch4", "30,000", "4", [
  ("A1", "Exhibit four. The giant anteater, with no teeth at all.", "Warm, amused."),
  ("A2", "Its nose finds ants with a sense of smell about forty times stronger than ours.", "Impressed."),
  ("A3", "Then out comes the tongue. It's about two feet long, and it's coated in sticky spit.", "Playful."),
  ("A4", "In and out, up to a hundred and fifty times a minute.", "A light, quick rhythm."),
  ("A5", "But the ants bite back. So it feeds for only about a minute at each nest.", "Sympathetic, a small laugh."),
  ("A6", "Then it walks away, and leaves the nest standing.", "Gentle."),
  ("A7", "Nest after nest, that adds up to about thirty thousand insects a day.", "Building to the number."),
  ("A8", "So who does the chewing? Its stomach! A strong, muscular stomach grinds them up.", "Question, then the answer, warm."),
  ("A9", "Thirty thousand ants a day, and not a single tooth.", "Smiling sign-off."),
 ]),
 ("ch5", "THE BALLOON", "5", [
  ("W1", "Exhibit five. Remember the little fish from the start?", "Knowing, a smile."),
  ("W2", "This is the black swallower. It's smaller than a ruler, and it lives deep in the dark.", "Hushed introduction."),
  ("W3", "Its jaws swing open incredibly wide.", "Slow, savouring 'wide'."),
  ("W4", "Its teeth fold back to let prey in, then lock to keep it there.", "Conspiratorial."),
  ("W5", "Scientists think it walks its jaws over its meal, one side, then the other.", "Rhythmic, step by step."),
  ("W6", "Its stomach stretches so thin, you can see the fish inside.", "Wonder."),
  ("W7", "It can swallow prey twice its length, and up to ten times its weight.", "Amazed, clear numbers."),
  ("W8", "But sometimes the meal is just too big.", "The turn, lower."),
  ("W9", "It starts to rot before it's digested. Gas builds up, and the fish floats to the surface.", "Wry, a touch sad."),
  ("W10", "In 2007, one about nineteen centimetres long was found with an eighty-six centimetre fish inside.", "Disbelief, careful with the numbers."),
 ]),
 ("ch6", "THE HEART", "6", [
  ("Y1", "Our last exhibit is brand new. A python.", "Excited but hushed, a secret."),
  ("Y2", "It swallows its prey whole, and it can go months without another meal.", "Calm, impressed."),
  ("Y3", "But digesting a meal this big is hard work.", "Knowing."),
  ("Y4", "Its metabolism shoots up to about forty times normal.", "Rising with 'shoots up'."),
  ("Y5", "Its gut grows. And so does its heart: about forty percent bigger in just two days.", "Wonder, clear '40 percent'."),
  ("Y6", "Then, once the meal is gone, everything shrinks back.", "Gentle, settling."),
  ("Y7", "So what tells the heart to grow? Scientists found the answer in the snake's blood.", "Curious, then a reveal."),
  ("Y8", "After dinner, the blood fills with fats, and three of them made the heart grow.", "Explaining, fascinated."),
  ("Y9", "When they gave the same mix to mice, the mouse hearts grew too.", "Delighted surprise."),
  ("Y10", "A snake's dinner, teaching us about hearts.", "Warm, thoughtful."),
 ]),
 ("ch7", "", "", [
  ("O1", "Six animals. Six impossible gulps.", "Warm, unhurried."),
  ("O2", "A net, an eyeball, a stomach that leaves home, a tongue, a balloon belly, and a growing heart.", "Fond list, light rhythm."),
  ("O3", "Which one surprised you most? Tell us in the comments.", "Friendly question, smiling."),
 ]),
]

PERSONA = """A night-shift museum guide giving one friend a private after-hours tour of a natural history hall called the
Hall of Impossible Gulps. Warm, curious and quietly delighted, with a soft smile in the voice and a dry, kind sense of humour.
She talks like a real person telling a friend her favourite stories: relaxed, close, natural breaths, small spontaneous reactions.
Never a trailer voice, never an announcer, never a children's-TV voice, never sing-song."""
SCENE = """Late at night in a dim museum hall. Display cases glow softly; footsteps echo. She walks her friend from exhibit to
exhibit, stopping at each glass case to tell how that animal swallows something impossible. Calm, intimate, unhurried but never slow."""
NOTES = """Conversational documentary pace, about 160 words per minute, with natural short pauses between sentences (under half a second).
Vary pitch and energy like real speech; no repeated melody at line ends. Numbers are spoken clearly ('sixty feet', 'three gallons',
'forty percent', 'thirty thousand', 'eighty-six centimetre'). The word 'gulp' is soft and playful, never shouted.
Breathe naturally. Stay warm and human throughout; hushed moments are quieter, not slower."""
TAGS_DEFAULT = "warm, natural"

UNIQUE = dict(format="Long-form museum night tour: 6 exhibits as chapters (16:9), cold open + outro question",
              persona="night-shift museum guide on a private after-hours tour of the Hall of Impossible Gulps",
              palette="moonlit museum navy + brass/gold, each exhibit its own habitat palette",
              music="night-hall celesta + strings theme (D minor 72 bpm) framing six exhibit compositions (guitar/flute, marimba/clarinet, pizzicato/vibes, kalimba/bass, pads/piano, marimba/cello)",
              signature_sfx="marble footsteps echoing in a big hall + glass display-case chime + celesta GULP sting",
              structure="cold open inside a glass case -> pull out to the hall -> title -> 6 x (footsteps, brass plaque, push into the glass, exhibit) -> outro roll call + question",
              new_chars="museum hall, display case with living miniatures, brass plaque, flashlight, lab mouse, blood vial, jungle floor, heat meter, stopwatch, gallon jug, seawater canal X-ray, scent ribbons, altitude bracket, saliva strands")

# per-chapter extra direction (retakes 16 Dec: the judge heard synthetic prosody on numbers/science phrases)
EXTRA_NOTES = {
 "ch4": "Say the numbers and body words lightly, the way you'd tell a friend over coffee: 'about two feet long' is a smiling aside, 'a strong, muscular stomach grinds them up' is relaxed and amused, never announced. Let pitch fall naturally at sentence ends.",
 "ch6": "Numbers are casual and warm, not presented: 'about forty times faster' and 'forty percent bigger' carry genuine surprise, like you still can't quite believe it. Keep sentence melodies varied and loose.",
}

# flat line list (for build.py listen/qa tools); the chapters above are the source
LINES = [l for c in CHAPTERS for l in c[3]]
