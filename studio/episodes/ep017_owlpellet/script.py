"""EP17 Owl pellet: mystery object (reverse reveal), told by a calm dawn forest ranger. Lines: (id, text, delivery note)."""
TITLE = "This Bird Throws Up Bones on Purpose! 🦉"
FORMAT = "Mystery object (reverse reveal): a lump found on the forest floor, rewound to the owl that made it"
LINES = [
 ("L1", "This lump came out of an owl's mouth. Why?", "Quiet, curious, crouched over the find; the 'Why?' is a soft genuine question."),
 ("L2", "Not poop. Fur and tiny bones.", "A small amused smile, leaning closer."),
 ("L3", "Rewind six hours: a barn owl spots a mouse.", "Hushed, a little suspense, keep it moving."),
 ("L4", "No chewing. Gulp! It swallows it whole.", "Matter-of-fact, then gently impressed; 'Gulp!' is soft and playful."),
 ("L5", "Soft parts get digested, but bones and fur can't.", "Explaining kindly, easy rhythm."),
 ("L6", "So the gizzard packs them into a tight pellet.", "Warm, a little delighted by the neat trick."),
 ("L7", "Hours later, the owl coughs it back up.", "Light, wry; narrate it, do not perform a cough."),
 ("L8", "The twist: scientists love these.", "Brighter, a turn in the story, still calm."),
 ("L9", "Tiny skulls show exactly what it ate.", "Fascinated, slower on 'tiny skulls'."),
 ("L10", "One or two a day. Like this lump.", "Warm and quiet, pointing back at the find; flows straight into the first line."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 tour guide, EP12 game-show host, EP13 soap narrator, EP14 radio host, EP15 stylist, EP16 arcade announcer).
PERSONA = """A calm, kind forest ranger in her forties on an early-morning trail walk, crouching by a mossy log to show a small group
something she has just found. Soft-spoken and warm, a gentle smile in the voice, quietly amazed by nature. She talks like a real
person to people right next to her: relaxed, conversational, natural breaths. Never a presenter voice, never theatrical, never childish."""
SCENE = """Dawn in a quiet woodland, birdsong far away. She keeps her voice low so as not to disturb the owl roosting above,
explains what the grey lump is, tells the story of the owl's night in a few easy sentences, and ends pointing back at the lump."""
NOTES = """Pace: EASY but BRISK, about 190 words per minute; the whole piece MUST fit in 27 seconds.
Pauses between lines are short (under a quarter of a second), never dramatic stops; calm does NOT mean slow.
Natural, relaxed conversational delivery with real breaths; vary pitch a little line to line like real speech, no sing-song.
Crisp consonants on 'gizzard', 'pellet', 'skulls', 'digested'. 'Gulp!' is soft and playful, not shouted.
Do not perform any sound effects: describe the cough, never cough. The last line is quiet and warm."""
TAGS = {"L1": "quiet curiosity", "L2": "amused", "L3": "hushed suspense", "L4": "gently impressed", "L5": "kind explaining",
        "L6": "delighted", "L7": "wry", "L8": "bright turn", "L9": "fascinated", "L10": "warm, quiet"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.28
MUST_SAY = {"L1": ["lump", "owl's", "mouth"], "L2": ["poop", "fur", "bones"], "L3": ["rewind", "six", "mouse"], "L4": ["chewing", "whole"],
            "L5": ["soft", "digested", "fur"], "L6": ["gizzard", "pellet"], "L7": ["hours", "coughs"], "L8": ["twist", "scientists"],
            "L9": ["skulls", "exactly"], "L10": ["two", "lump"]}
WHOLE_VO = True
UNIQUE = dict(format="Mystery object (reverse reveal): a lump found on the forest floor, rewound to the owl that made it",
              persona="calm dawn forest ranger crouched by a mossy log, showing a small group her find",
              palette="misty dawn woodland: sage green + peach sunrise + moss, night-blue moonlit meadow for the rewind, warm lab-lamp amber",
              music="D major 84 bpm fingerpicked nylon guitar + soft flute + upright-bass pizz (woodland walk)",
              signature_sfx="clock-hands rewind tick-whirr + feathery owl swoop + squishy gizzard compactor squeeze + soft 'hack' puff",
              structure="cold-open lump on the log under a magnifier -> lens shows fur + bones, POOP? crossed out -> clock spins back 6 h to night -> "
                        "owl swoops on a mouse -> GULP whole -> GULP-CAM X-ray owl: soft parts dissolve, bones+fur stay -> gizzard compactor -> pellet -> "
                        "clock jumps forward, HACK, pellet drops onto the log -> twist: gloved tweezers open it on a lab tray, tiny skull ringed -> 1-2 A DAY -> back to the lump (loop)",
              new_chars="barn owl (perched, swooping, head-tilt swallow, X-ray cut-away with stomach + gizzard), field mouse, owl pellet (fuzzy, bones poking out, opened), "
                        "magnifying glass with X-ray lens, rewind clock, gloved tweezers, lab tray with grid, tiny mouse skull, mossy log")
