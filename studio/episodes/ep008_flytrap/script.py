"""EP08 Venus flytrap: countdown thriller (a touch counter on screen). Lines: (id, text, delivery note)."""
TITLE = "This Plant Can Count to Five! 🪰"
FORMAT = "Countdown / counter thriller (touch counter on screen)"
LINES = [
 ("L1", "This plant can count. What's it counting?", "Low, teasing, a grin in the voice; lift on the question."),
 ("L2", "A fly lands, and bumps a tiny hair. One.", "Storyteller, unhurried; 'One.' quiet and ominous."),
 ("L3", "One touch might be a raindrop. So the trap waits.", "Hushed, suspense building."),
 ("L4", "A second bump, seconds later. Two. Snap!", "Tension then a sharp, quick 'Snap!'"),
 ("L5", "Shut in a tenth of a second!", "Amazed, fast."),
 ("L6", "But here's the catch: snapping isn't eating.", "Leaning in, conspiratorial; small smile on 'catch'."),
 ("L7", "A twig can't kick, so the trap reopens.", "Light, almost a shrug."),
 ("L8", "But a fly kicks. Three, four, five!", "Counting with rising suspense, each number bigger."),
 ("L9", "Five means food. The juices flood in. Gulp!", "Deliciously spooky, then a satisfied 'Gulp!'"),
 ("L10", "Days later, the trap swings open,", "Calm, slower, like the sun coming up."),
 ("L11", "and starts counting all over again.", "Soft, teasing, flowing back into the first line."),
]

# Voice performance for THIS episode only (never reuse a previous persona: EP06 sports commentator, EP07 pond naturalist).
PERSONA = """A woman telling a spooky-fun story around a campfire to friends and their kids: suspense with a grin, a real storyteller,
counting the numbers like a thriller countdown. Natural and warm, with breath and small smiles; never an announcer, never a trailer voice."""
SCENE = """Late evening by a campfire at the edge of a Carolina bog. She leans in towards the listeners, keeps them hanging on every number,
then lets them off the hook with a playful 'Gulp!' and a soft ending that circles back to the start."""
NOTES = """Pace: FAST and gripping, about 200 words per minute; the whole piece MUST fit in 28 seconds. Pauses are tiny beats (under a quarter of a second), never dramatic stops; keep the momentum like a thriller countdown.
The counted numbers 'One', 'Two', 'Three, four, five!' rise in tension, each a little bigger than the last, rattled off quickly.
'Snap!' and 'Gulp!' are quick and playful, not shouted. 'a tenth of a second' is clear and amazed.
Vary pitch and energy line to line like real conversation; no sing-song rhythm, no cartoon voice. The last line is soft and teasing."""
TAGS = {"L1": "teasing", "L2": "storytelling", "L3": "hushed", "L4": "suspense, then sharp", "L5": "amazed",
        "L6": "conspiratorial", "L7": "lightly", "L8": "rising suspense", "L9": "spooky delight", "L10": "calm", "L11": "softly"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["count"], "L2": ["one"], "L3": ["raindrop"], "L4": ["two", "snap"], "L5": ["tenth"], "L6": ["catch"], "L7": ["twig", "kick", "reopens"],
            "L8": ["three", "four", "five"], "L9": ["five", "juices", "gulp"], "L10": ["days"], "L11": ["counting"]}
WHOLE_VO = True
UNIQUE = dict(format="Countdown / counter thriller (touch counter on screen)", persona="campfire storyteller counting a thriller countdown",
              palette="dusky Carolina bog: olive + amber dusk, crimson trap, electric-lime counter",
              music="D minor 108 bpm cello ostinato + woodblock clock-tick + celesta",
              signature_sfx="rising electric 'count' blip per hair touch + trap clamp with tooth rattle + fly buzz",
              structure="cold-open snap -> count 1-2 -> snap speed -> twig twist -> count 3-5 -> juices -> sun/moon time-lapse -> reset",
              new_chars="venus flytrap (trap head, stalk, trigger hairs), housefly-style fly, twig, LED touch counter, sun/moon dial")
