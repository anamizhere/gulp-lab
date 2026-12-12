"""EP14 Black swallower: deep-sea mystery reveal (late-night radio case file). Lines: (id, text, delivery note)."""
TITLE = "This Fish Swallows Fish Bigger Than Itself! 😱"
FORMAT = "Mystery object (reverse reveal): a glowing shape in the abyss, revealed piece by piece"
LINES = [
 ("L1", "This tiny fish ate one twice its length. How?", "Hushed, intrigued, a wry smile; the 'How?' hangs in the air."),
 ("L2", "Meet the black swallower, smaller than a ruler.", "Introducing tonight's case, low and amused."),
 ("L3", "In the dark, its jaws swing open wide.", "Slow, spooky, savouring 'wide'."),
 ("L4", "Its teeth fold back to let dinner in.", "Conspiratorial, a little delighted."),
 ("L5", "It probably walks its jaws up, bite by bite.", "Rhythmic, step by step."),
 ("L6", "Its belly stretches thin as a balloon. Gulp!", "Building wonder, then a soft satisfied 'Gulp!'"),
 ("L7", "Up to ten times its own weight!", "Amazed, a quick lift."),
 ("L8", "But sometimes, dinner's too big to digest.", "The twist: drop the voice, lean into the mic."),
 ("L9", "It spoils, gas builds, and the fish floats up.", "Wry, half a laugh, rising with 'floats up'."),
 ("L10", "One was found with a fish four times its length!", "Disbelief, the big reveal of the night."),
 ("L11", "The year's biggest gulp? This tiny fish.", "Warm, slow, signing off; flows straight back into the first line."),
]

# Voice performance for THIS episode only (EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09-EP13 their own personas: never reuse).
PERSONA = """A late-night radio host of a mystery show, on air after midnight on New Year's Eve week: hushed, wry and intimate,
close to the microphone, treating the black swallower like tonight's strange case file. Warm smiles in the voice, a dry sense of humour,
genuinely amazed by the reveals. Natural and human with small breaths; never a trailer voice, never a horror voice, never an announcer."""
SCENE = """A small dim radio studio, one desk lamp, rain on the window. She leans into the mic and tells listeners about a little fish
from the deep sea, revealing the mystery one clue at a time, then signs off softly in a way that circles back to the opening question."""
NOTES = """Pace: BRISK and flowing, about 210 words per minute, like a host with only thirty seconds of airtime left; the whole piece MUST fit in 29 seconds.
Pauses between lines are tiny beats (under a quarter of a second), never dramatic stops; hushed does NOT mean slow.
Close-mic, soft but clear consonants: 'swallower', 'ruler', 'digest', 'four times its length' must be crisp.
'Gulp!' is soft and playful, not shouted. 'ten times' and 'four times' carry the amazement.
Vary pitch and energy line to line like real conversation; no sing-song rhythm, no spooky growl. The last line is warm and quiet."""
TAGS = {"L1": "hushed intrigue", "L2": "wry introduction", "L3": "slow, spooky", "L4": "conspiratorial", "L5": "rhythmic",
        "L6": "wonder, then playful", "L7": "amazed", "L8": "low twist", "L9": "wry", "L10": "disbelief", "L11": "warm sign-off"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.28
MUST_SAY = {"L1": ["tiny", "twice", "length"], "L2": ["swallower", "ruler"], "L3": ["dark", "jaws", "wide"], "L4": ["teeth", "dinner"],
            "L5": ["walks", "bite"], "L6": ["belly", "balloon", "gulp"], "L7": ["ten", "weight"], "L8": ["digest"],
            "L9": ["gas", "floats"], "L10": ["four", "length"], "L11": ["biggest", "tiny"]}
WHOLE_VO = True
UNIQUE = dict(format="Mystery object (reverse reveal): a glowing shape in the abyss, revealed piece by piece",
              persona="late-night radio mystery host, hushed and wry, reading tonight's case file",
              palette="abyss navy-black + bioluminescent cyan/violet glow, red marker accents",
              music="F# minor 70 bpm deep pads + low piano + sparse glass harmonics",
              signature_sfx="creaky jaw-hinge creak + rubbery balloon-belly stretch + rising gas-bubble burble + searchlight swell",
              structure="cold-open glowing balloon belly -> searchlight reveals the fish -> ruler size slam -> jaw creak open -> teeth fold -> jaw-walk GULP-CAM -> balloon belly x10 -> twist: gas floats it up -> 2007 x4 file reveal -> sink back to the dark (loop)",
              new_chars="black swallower (hinged jaws, folding teeth, stretchy see-through belly), snake mackerel prey, searchlight beam + darkness mask, ruler, depth gauge, gas bubbles, case-file photo card with stamp, plankton bursts")
