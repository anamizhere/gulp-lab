"""EP16 Python heart: myth trial staged as a retro arcade game (TRUE/FALSE verdict stamp). Lines: (id, text, delivery note)."""
TITLE = "This Snake's Heart Grows After Dinner! 🐍"
FORMAT = "Myth trial (arcade TRUE/FALSE verdict stamp)"
LINES = [
 ("L1", "This snake's heart grows after dinner. True or false?", "Easy, curious, a small smile; a real question to a friend."),
 ("L2", "Player one: a python. Mission: one giant meal.", "Relaxed, telling it like a game she knows by heart."),
 ("L3", "No chewing: down it goes whole.", "Quietly impressed."),
 ("L4", "Next level: digesting takes power.", "Matter-of-fact, a little lift."),
 ("L5", "Metabolism blasts to forty times normal.", "Genuinely amazed but not loud; 'forty times' clear."),
 ("L6", "Power-up one: the gut grows bigger.", "Light, conversational."),
 ("L7", "Power-up two: the heart grows forty percent in two days.", "Warm wonder; every number clear."),
 ("L8", "But wait: power-ups don't last.", "Softer, a knowing aside."),
 ("L9", "Dinner digested? Everything shrinks back.", "Gently amused."),
 ("L10", "Then months without another meal.", "Relaxed."),
 ("L11", "Until the next one... Gulp! Verdict: true.", "A quick soft 'Gulp!', then a warm, satisfied 'true'."),
 ("L12", "Heart power-up unlocked.", "Warm, easy, flowing back to the start."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 theme-park guide, EP12 game-show host, EP14 radio mystery host, EP15 makeover-show host).
PERSONA = """A woman who runs a small retro arcade, sweeping up after closing time and chatting with a regular about her favourite
game. Warm, quick-talking, quietly amused, completely natural: a real person talking, not an announcer, not a hype voice, never robotic."""
SCENE = """The arcade is closed, the neon is humming, one cabinet still glowing. She leans on it and tells the regular the python level,
like a true story she loves: is the claim TRUE or FALSE? Low-key and conversational, smiling, with a softer aside at the twist."""
NOTES = """Pace: BRISK and flowing, about 210 words per minute, like she is telling it before the last bus leaves; the whole piece MUST fit
in 29 seconds. Relaxed does NOT mean slow. Pauses between lines are tiny beats (under a quarter of a second), never dramatic stops;
keep the energy rolling from line to line. Normal talking volume and pitch; no shouting, no announcer voice, no sing-song rises.
Numbers are clear but said plainly: 'forty times', 'forty percent', 'two days'. 'Power-up one' and 'Power-up two' are casual game words.
'But wait' is a little softer, not slower. 'Gulp!' is short and light. 'Verdict: true' is warm and satisfied. The last line flows back to the start."""
TAKE_MAX_PAUSE = 0.28
TAGS = {"L1": "curious", "L2": "relaxed", "L3": "impressed", "L4": "matter-of-fact", "L5": "amazed", "L6": "light", "L7": "warm wonder",
        "L8": "soft aside", "L9": "amused", "L10": "relaxed", "L11": "light, then satisfied", "L12": "warm"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["heart", "dinner", "true", "false"], "L2": ["python", "meal"], "L3": ["chewing", "whole"], "L4": ["digesting"],
            "L5": ["metabolism", "forty"], "L6": ["gut"], "L7": ["heart", "forty", "percent", "two", "days"], "L8": ["last"],
            "L9": ["digested", "shrinks"], "L10": ["months"], "L11": ["gulp", "verdict", "true"], "L12": ["unlocked"]}
WHOLE_VO = True
UNIQUE = dict(format="Myth trial (arcade TRUE/FALSE verdict stamp)",
              persona="arcade owner after closing time, chatting to a regular about her favourite game (warm, relaxed)",
              palette="arcade neon green + jungle black + heart red, pixel-gold score text",
              music="A minor 140 bpm square-wave lead + synth bass + arcade drum kit (GM synth programs)",
              signature_sfx="8-bit power-up arpeggio + coin-insert chime + heart 'pump-up' thump",
              structure="cold-open X-ray python, heart pumping bigger, TRUE/FALSE? -> PLAYER 1 start screen -> whole swallow -> metabolism meter "
                        "blasts to 40x -> POWER-UP 1 gut grows -> POWER-UP 2 heart +40% in 2 days (day counter) -> twist: power-down, everything "
                        "shrinks -> months calendar flip (fasting) -> next meal GULP -> TRUE stamp -> heart powers up again (loop)",
              new_chars="python (side body with X-ray window, heart, gut), arcade TRUE/FALSE buttons, metabolism meter, pixel score text, rat-shaped meal silhouette, month calendar")
