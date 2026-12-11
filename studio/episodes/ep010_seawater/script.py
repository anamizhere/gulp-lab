"""EP10 Seawater: versus race (fresh-water glass vs seawater glass, one cell each). Lines: (id, text, delivery note)."""
TITLE = "This Water Makes You Even Thirstier! 🌊"
FORMAT = "Versus race (two glasses, two cells)"
LINES = [
 ("L1", "This glass of water makes you thirstier. How?", "Wry, a little puzzled smile; lift on 'How?'"),
 ("L2", "Race! Fresh water versus seawater, one cell each.", "Bright, brisk, calling the start from the lifeguard chair."),
 ("L3", "Fresh water slips in. Its cell plumps up.", "Easy, pleased, a relaxed smile."),
 ("L4", "Seawater? Three and a half percent salt.", "Eyebrow raised, the number landed clearly."),
 ("L5", "Salt pulls water out of cells. Squeeze!", "Concerned, quicker; 'Squeeze!' tight and playful."),
 ("L6", "The kidneys must flush that salt.", "Matter-of-fact, steady."),
 ("L7", "But they can't make urine as salty as seawater.", "Leaning in, the catch revealed."),
 ("L8", "So they spend extra water... more than you drank!", "Building, then genuinely surprised on the last words."),
 ("L9", "The salty racer ends up drier.", "Sympathetic, a little rueful."),
 ("L10", "Fresh water hits the finish. Gulp! Winner.", "Warm and cheerful; 'Gulp!' quick and playful."),
 ("L11", "The salty glass? Back to the start:", "Light, teasing, flowing straight back into the first line."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist,
# EP08 campfire storyteller, EP09 heist crew boss).
PERSONA = """A friendly, sun-tanned beach lifeguard in her high chair at sunset, chatting to curious swimmers about a race she is
watching between two glasses of water. Warm, wry and quick-talking, with a grin; she loves calling this race.
Natural and conversational, with breath; never an announcer, never a trailer voice, never a cartoon."""
SCENE = """Golden-hour beach, waves behind her. She calls the race like a friendly beach-games referee, gets a little concerned for the
salty racer, enjoys the surprising twist, cheers the fresh-water winner with a quick playful 'Gulp!', then teases her way back to the start."""
NOTES = """Pace: FAST and lively, about 200 words per minute; the whole piece MUST fit in 27 seconds. Pauses are tiny beats (under a quarter of a second), never stops;
keep the momentum of a race call from line to line.
'Three and a half percent' is clear and savoured. 'Squeeze!' is tight and playful. 'more than you drank!' is a real surprise.
'urine' is said clearly. 'Gulp!' is quick and playful, not shouted.
Vary pitch and energy line to line like real conversation; no sing-song rhythm. The last line is light and flows into the first."""
TAGS = {"L1": "wry", "L2": "bright", "L3": "pleased", "L4": "eyebrow raised", "L5": "concerned, then tight", "L6": "matter-of-fact",
        "L7": "leaning in", "L8": "building, then surprised", "L9": "rueful", "L10": "cheerful", "L11": "teasing"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["thirstier"], "L2": ["fresh", "seawater"], "L3": ["plumps"], "L4": ["half", "percent", "salt"], "L5": ["salt", "squeeze"],
            "L6": ["kidneys"], "L7": ["urine", "salty"], "L8": ["extra", "drank"], "L9": ["drier"], "L10": ["finish", "gulp", "winner"], "L11": ["start"]}
WHOLE_VO = True
UNIQUE = dict(format="Versus race (two glasses, two cells)", persona="sunset beach lifeguard calling a friendly race from her chair",
              palette="dusk beach race track: deep teal + magenta sunset, aqua fresh lane vs salmon-rust salty lane, chalk-white track lines",
              music="G major 124 bpm steel drums + nylon-string strum + shaker (beach race)",
              signature_sfx="three-beep race start + cell inflate squeak / deflate wheeze + finish-line bell",
              structure="cold-open split shrink -> start beeps -> lap 1 fresh plumps -> salt meter slam -> squeeze -> kidney checkpoint (GULP-CAM) -> OUT>IN twist scoreboard -> finish line gulp -> rewind to start",
              new_chars="water cell racer (plump/shrunk), fresh and salty glass racers with faces, kidney checkpoint character, salt crystals, salt meter, race lanes + finish line, water in/out scoreboard")
