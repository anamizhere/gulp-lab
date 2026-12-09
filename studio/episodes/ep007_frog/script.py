"""EP07 Frog: GULP-CAM X-ray inside the head. Lines: (id, text, delivery note)."""
TITLE = "This Frog Swallows With Its Eyeballs! 🐸"
FORMAT = "GULP-CAM POV journey (X-ray inside the head)"
WHOLE_STYLE = "a warm, playful, curious YouTube Short narrator, female, natural and lively, about 175 words per minute, tight pauses, a tiny pause before each reveal"
LINES = [
 ("L1", "This frog swallows dinner... with its eyeballs. How?", "Hushed and amazed; lift on 'How?'"),
 ("L2", "Its tongue flips out... Snap!", "Quick and playful; crisp 'Snap!'"),
 ("L3", "That tongue is ten times softer than yours.", "Impressed, leaning in."),
 ("L4", "Frog spit turns runny... then thick and sticky!", "Fun, a bit gross-out, rhythmic."),
 ("L5", "But frogs can't chew. So how does it go down?", "Puzzled, building the question."),
 ("L6", "X-ray on. Watch the eyes.", "Low, secretive, like switching on a gadget."),
 ("L7", "They sink right down into its mouth...", "Slow and amazed."),
 ("L8", "and shove the cricket toward its throat. Gulp!", "Building, then a big satisfied 'Gulp!'"),
 ("L9", "Twist! Scientists stopped the eyes from helping,", "Sudden, conspiratorial."),
 ("L10", "and frogs needed seventy-four percent more swallows!", "Punchy, surprised by the number."),
 ("L11", "So next time a frog blinks... watch closely.", "Warm, teasing, trailing off into the loop."),
]

# Voice performance for THIS episode only (each episode gets its own persona; never reuse a previous one).
PERSONA = """A young female field naturalist crouched at the edge of a pond at night, talking to a friend beside her.
Real, unpolished, delighted: a natural speaking voice with breath, small smiles and genuine surprise, never an announcer, never a 'YouTube voice'."""
SCENE = """Midnight, moonlit pond, crickets chirping. She has spotted a frog about to eat and keeps her voice low so she doesn't scare it.
Halfway through she flicks on an imaginary X-ray gadget and becomes a giddy science nerd, then lands the final number like a shared secret."""
NOTES = """Pace: brisk and lively, about 185 words per minute overall (the whole piece must fit in about 28 seconds). Only the first line is hushed; keep pauses short (a beat, not a stop).
Vary pitch and energy line to line like real conversation; no sing-song rhythm, no exaggerated cartoon voice.
'Snap!' and 'Gulp!' are quick, playful sound words, not shouted. 'seventy-four percent' is clear and punchy.
The last line trails off softly, as if she leans closer to watch."""
TAGS = {"L1": "whispers", "L2": "playful", "L3": "impressed", "L4": "amused", "L5": "curious",
        "L6": "excited whisper", "L7": "amazed", "L8": "building excitement", "L9": "conspiratorial",
        "L10": "surprised", "L11": "softly"}
MAX_PAUSE = 0.35
MUST_SAY = {"L2": ["snap"], "L3": ["ten"], "L4": ["spit", "runny", "thick", "sticky"], "L6": ["xray", "watch", "eyes"], "L8": ["gulp"], "L9": ["twist"], "L10": ["seventy", "four", "percent"], "L11": ["watch"]}
WHOLE_VO = True   # the chosen take is used as one continuous performance
UNIQUE = dict(format="GULP-CAM POV journey (X-ray inside the head)", persona="hushed night-time pond naturalist turned giddy X-ray nerd", palette="moonlit teal/violet pond + x-ray cyan + lab purple",
              music="A minor 96 bpm kalimba + upright bass, vibraphone in x-ray", signature_sfx="elastic tongue snap + X-ray power-up + eyeball squelch", structure="catch -> tongue/spit facts -> X-ray mechanism -> lab-test twist -> bar chart", new_chars="frog (front/side/x-ray), cricket")
TAKE_MAX_PAUSE = 0.28   # 9 Dec: takes ran 35-38 s; cap dead air (no time-stretch)
