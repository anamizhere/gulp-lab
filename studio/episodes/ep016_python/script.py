"""EP16 Python heart: myth trial staged as a retro arcade game (TRUE/FALSE verdict stamp). Lines: (id, text, delivery note)."""
TITLE = "This Snake's Heart Grows After Dinner! 🐍"
FORMAT = "Myth trial (arcade TRUE/FALSE verdict stamp)"
LINES = [
 ("L1", "This snake's heart grows after dinner. True or false?", "Big arcade-cabinet hype, a grin; punchy question."),
 ("L2", "Player one: a python. Mission: one giant meal.", "Announcer calling the start screen, crisp and bright."),
 ("L3", "No chewing allowed. Down it goes, whole!", "Playful, impressed, quick."),
 ("L4", "Next level: digesting it takes serious power.", "Revving up, building."),
 ("L5", "Its metabolism blasts up to forty times normal!", "Number slam, thrilled; 'forty times' clear."),
 ("L6", "Power-up one: the gut grows bigger.", "Bonus-round call, upbeat."),
 ("L7", "Power-up two: the heart grows forty percent, in two days!", "Peak hype, every number clear."),
 ("L8", "But wait. Power-ups don't last forever.", "Sudden drop, sly and hushed."),
 ("L9", "Dinner digested? Everything shrinks right back.", "Comic deflation, light."),
 ("L10", "Then it can go months without another meal.", "Amused, a touch slower."),
 ("L11", "Until the next one comes along... Gulp! Verdict: true!", "Tension, playful 'Gulp!', then a proud ringing 'true!'"),
 ("L12", "Heart power-up, unlocked again!", "Warm, winding back to the start screen."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 theme-park guide, EP15 makeover-show host).
PERSONA = """A woman who is the voice of a retro arcade game, calling a player's power-ups from inside the cabinet: bright, punchy,
playful, with a smile you can hear. A real person having fun, not a robot voice and not a movie-trailer voice."""
SCENE = """A neon arcade at night. She is calling a game show of a level: is the claim TRUE or FALSE? She hypes each power-up like
a high score, drops to a sly whisper at the twist, then stamps the verdict with a proud, ringing 'true!'"""
NOTES = """Pace: FAST and bouncy, about 195 words per minute; the whole piece MUST fit in 29 seconds. Pauses are tiny beats (under a quarter
of a second), never dramatic stops. Numbers are crisp: 'forty times', 'forty percent', 'two days'.
'Power-up one' and 'Power-up two' sound like arcade call-outs, but natural and human. 'But wait' drops in volume, a sly aside.
'Gulp!' is quick and playful, not shouted. 'Verdict: true!' rings out clearly as the word TRUE.
Vary pitch and energy like real speech; no sing-song rhythm, no cartoon voice. The last line is warm and flows back to the start."""
TAGS = {"L1": "hyped", "L2": "announcer", "L3": "playful", "L4": "building", "L5": "thrilled", "L6": "upbeat", "L7": "peak hype",
        "L8": "sly whisper", "L9": "comic deflation", "L10": "amused", "L11": "tension, then proud", "L12": "warm"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["heart", "dinner", "true", "false"], "L2": ["python", "meal"], "L3": ["chewing", "whole"], "L4": ["digesting"],
            "L5": ["metabolism", "forty"], "L6": ["gut"], "L7": ["heart", "forty", "percent", "two", "days"], "L8": ["last"],
            "L9": ["digested", "shrinks"], "L10": ["months"], "L11": ["gulp", "verdict", "true"], "L12": ["unlocked"]}
WHOLE_VO = True
UNIQUE = dict(format="Myth trial (arcade TRUE/FALSE verdict stamp)",
              persona="retro arcade-game announcer calling power-ups from inside the cabinet",
              palette="arcade neon green + jungle black + heart red, pixel-gold score text",
              music="A minor 140 bpm square-wave lead + synth bass + arcade drum kit (GM synth programs)",
              signature_sfx="8-bit power-up arpeggio + coin-insert chime + heart 'pump-up' thump",
              structure="cold-open X-ray python, heart pumping bigger, TRUE/FALSE? -> PLAYER 1 start screen -> whole swallow -> metabolism meter "
                        "blasts to 40x -> POWER-UP 1 gut grows -> POWER-UP 2 heart +40% in 2 days (day counter) -> twist: power-down, everything "
                        "shrinks -> months calendar flip (fasting) -> next meal GULP -> TRUE stamp -> heart powers up again (loop)",
              new_chars="python (side body with X-ray window, heart, gut), arcade TRUE/FALSE buttons, metabolism meter, pixel score text, rat-shaped meal silhouette, month calendar")
