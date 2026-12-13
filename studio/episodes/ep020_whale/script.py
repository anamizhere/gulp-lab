"""EP20 Whale: myth trial (verdict stamp) staged as a tiny seaside night court: exhibits, evidence tags, a gavel and a MYTH stamp.
Lines: (id, text, delivery note)."""
TITLE = "Could a Whale Swallow You Whole? 🐋"
FORMAT = "Myth trial (seaside night court: exhibits, evidence tags, gavel, MYTH stamp)"
LINES = [
 ("L1", "Could a whale swallow you whole? Court's in session.", "Calm and curious, a small smile; 'whole?' a real question, then easy and dry."),
 ("L2", "Exhibit one: a humpback scooped up a diver.", "Unhurried, matter-of-fact, reading the file."),
 ("L3", "He spent about thirty seconds in its mouth.", "Quietly impressed; 'thirty seconds' clear and plain."),
 ("L4", "Then it spat him out.", "Dry, gently amused."),
 ("L5", "Its throat? About the size of a fist.", "A small lift on 'throat?', then plain and warm."),
 ("L6", "Even blue whales have narrow throats.", "Calm, a touch of wonder."),
 ("L7", "But exhibit two: the sperm whale.", "A soft turn, a little lower; not dramatic."),
 ("L8", "Its throat fits giant squid, and maybe a person.", "Steady; 'maybe a person' slightly slower, quiet."),
 ("L9", "So has one ever swallowed anyone?", "A real, curious question, friendly."),
 ("L10", "Not once on record. Verdict: myth.", "Warm and certain; 'myth' settled and satisfied, never loud."),
 ("L11", "So next time you swim with whales, wonder:", "Light and warm, flowing straight back into the first line."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 tour guide, EP12 game-show host, EP13 soap narrator, EP14 radio host, EP15 stylist,
# EP16 arcade owner, EP17 forest ranger, EP18 aquarium keeper, EP19 night-shift flight controller).
PERSONA = """A calm, kind small-town magistrate in her fifties who runs a tiny seaside court, hearing one odd case after hours with a
cup of tea. Unhurried but brisk, dry gentle humour, warm, completely natural: a real person talking across a desk to a friend,
with natural breaths. Never a courtroom-drama voice, never a presenter or announcer, never robotic, never theatrical, never childish."""
SCENE = """Evening in a small wood-panelled courtroom by the harbour, rain on the windows, the lamp on. She leafs through the exhibits of
a funny old claim, 'a whale could swallow you whole', smiles, and settles it kindly, then hands the file back for the next visitor."""
NOTES = """Pace: EASY but BRISK, about 190 words per minute; the whole piece MUST fit in 28 seconds.
Pauses between lines are short (under a quarter of a second), never dramatic stops; calm does NOT mean slow.
Natural, relaxed conversational delivery with real breaths; vary pitch a little line to line like real speech, no sing-song.
'Exhibit one' and 'exhibit two' are said casually, like reading labels. Clear consonants on 'humpback', 'thirty seconds', 'fist',
'sperm whale', 'giant squid'. 'Verdict: myth' is warm and certain, never loud. No gavel sounds or effects with the voice.
The last line is light and flows back to the start."""
TAGS = {"L1": "calm curiosity", "L2": "matter-of-fact", "L3": "quietly impressed", "L4": "dry amusement", "L5": "plain, warm",
        "L6": "calm wonder", "L7": "soft turn", "L8": "steady, quiet", "L9": "curious", "L10": "warm, certain", "L11": "light"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.28
MUST_SAY = {"L1": ["whale", "swallow", "whole", "court"], "L2": ["exhibit", "humpback", "diver"], "L3": ["thirty", "seconds", "mouth"],
            "L4": ["spat"], "L5": ["throat", "fist"], "L6": ["blue", "narrow"], "L7": ["exhibit", "sperm"],
            "L8": ["giant", "squid", "person"], "L9": ["swallowed", "anyone"], "L10": ["record", "verdict", "myth"],
            "L11": ["swim", "whales", "wonder"]}
WHOLE_VO = True
UNIQUE = dict(format="Myth trial (seaside night court: numbered exhibits, evidence tags, gavel, MYTH stamp)",
              persona="calm small-town seaside magistrate settling an odd claim after hours (dry, warm)",
              palette="deep teal/indigo ocean + warm walnut courtroom wood and lamp amber, evidence-tag manila, stamp red",
              music="F major 84 bpm walking acoustic upright bass (GM 32) + celesta + soft brushed snare (gentle courtroom-jazz shuffle)",
              signature_sfx="wooden gavel knock (two raps) + evidence-tag rubber-stamp thunk + whale 'ptoo' spit burble",
              structure="cold-open: diver inside a humpback's closing mouth, hook SWALLOWED WHOLE? -> gavel, court in session -> EXHIBIT 1 tag "
                        "on the humpback -> ~30 s stopwatch in the dark mouth -> spit-out burst -> GULP-CAM X-ray: throat ring + fist icon "
                        "(red ring) -> blue whale giant silhouette, tiny throat pipe -> twist: EXHIBIT 2 sperm whale, wide gullet X-ray, giant "
                        "squid slides down (GULP sting) + person outline 'maybe' -> case file 0 CASES on record -> MYTH stamp + gavel -> "
                        "file closes to the harbour, humpback mouth opens again (loop)",
              new_chars="humpback whale (side view, pleated throat, opening mouth with baleen), sperm whale (box head, X-ray gullet), blue whale "
                        "silhouette, cartoon diver (mask, fins, bubbles), giant squid; props: gavel + block, evidence tag, MYTH stamp, case file, "
                        "fist icon, courtroom window bg")
