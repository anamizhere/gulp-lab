"""EP18 Japanese eel: heist / escape mission (prison-break X-ray), told by a calm night-shift aquarium keeper. Lines: (id, text, delivery note)."""
TITLE = "This Eel Escapes From Inside a Fish! 😮"
FORMAT = "Heist / escape mission (prison break): an eel breaks out of a fish's stomach, steps on a mission map"
LINES = [
 ("L1", "This eel got swallowed whole. How does it escape?", "Low and plain, like pointing at the screen; the question falls at the end, no rising sing-song."),
 ("L2", "The plan starts deep inside a hungry fish's stomach.", "Low and easy, a little conspiratorial."),
 ("L3", "Scientists watched on X-ray video.", "Matter-of-fact, gently impressed."),
 ("L4", "First, it has to find the way back up.", "Plain and easy, as if thinking it through."),
 ("L5", "So it turns around and crawls back, tail first.", "Following it with your eyes, easy rhythm."),
 ("L6", "But the exit isn't the mouth.", "A small knowing smile, quiet."),
 ("L7", "It's the gills. The tail pokes right out.", "Quietly pleased, matter-of-fact, no exclamation."),
 ("L8", "Then it wriggles free, in about a minute.", "Relieved and warm."),
 ("L9", "Out of thirty-two swallowed eels, nine escaped.", "Clear and steady on the numbers."),
 ("L10", "Most didn't make it. But watch this one.", "Softer, honest, then warm again, nodding at the screen; flows straight into the first line."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 tour guide, EP12 game-show host, EP13 soap narrator, EP14 radio host, EP15 stylist,
# EP16 arcade owner, EP17 forest ranger).
PERSONA = """A kind, calm aquarium keeper in her thirties on the night shift, sitting beside a new colleague in front of a glowing
X-ray monitor in a dim back room. She has watched this clip many times and still loves it. Soft-spoken, warm, a little amused,
talking like a real person to someone right next to her: relaxed, conversational, natural breaths. Never a presenter voice,
never theatrical, never a movie-trailer voice, never childish."""
SCENE = """Late at night behind the public tanks, pumps humming softly. She replays an X-ray clip of a small eel inside a fish
and walks her colleague through the eel's escape like the steps of a little plan, then nods back at the screen as it starts again."""
NOTES = """Pace: EASY but BRISK, about 190 words per minute; the whole piece MUST fit in 26 seconds.
Pauses between lines are short (under a quarter of a second), never dramatic stops; calm does NOT mean slow.
Natural, relaxed conversational delivery with real breaths; vary pitch a little line to line like real speech, no sing-song.
Crisp consonants on 'gills', 'tail', 'wriggles', 'thirty-two', 'escaped'.
LOW ENERGY and understated: speak to ONE person sitting next to you, like real late-night small talk.
Keep pitch movement small and natural; questions fall, never a rising announcer lilt; no emphasis on every line.
No sound effects, no whispering, no dramatic movie voice, no presenter energy. The last line is warm and quiet."""
TAGS = {"L1": "quiet intrigue", "L2": "low, conspiratorial", "L3": "gently impressed", "L4": "reading the plan", "L5": "following along",
        "L6": "knowing smile", "L7": "quietly delighted", "L8": "relieved", "L9": "steady numbers", "L10": "soft, then warm"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.28
MUST_SAY = {"L1": ["eel", "swallowed", "escape"], "L2": ["plan", "stomach"], "L3": ["scientists", "video"], "L4": ["first", "way"],
            "L5": ["turns", "tail"], "L6": ["exit", "mouth"], "L7": ["gills", "tail"], "L8": ["wriggles", "minute"],
            "L9": ["thirty", "nine", "escaped"], "L10": ["most", "watch"]}
WHOLE_VO = True
UNIQUE = dict(format="Heist / escape mission (prison break): steps on an X-ray mission map, exit sign at the gill",
              persona="calm night-shift aquarium keeper showing a colleague an X-ray clip on a monitor",
              palette="murky river dusk: olive-brown water + jade weeds, X-ray ice-blue monitor glow, EXIT-sign green + warning orange",
              music="C minor 100 bpm muted clavinet ostinato + soft timpani pulses + celesta glints (quiet escape caper)",
              signature_sfx="rubbery eel wriggle squeak + gill-cover 'flup' flap + mission stopwatch tick",
              structure="cold-open X-ray: eel tail poking out of the gill -> rewind snap to the fish gulping the eel (GULP sting) -> X-ray monitor "
                        "frame, SCIENTISTS see it -> mission map STEP 1: dotted route back up -> eel turns, crawls tail first -> STEP 2: mouth EXIT crossed out -> "
                        "twist: EXIT sign lights at the gill, tail pokes out -> wriggles free, stopwatch ~1:00 -> fish gulps at empty water (GULP? miss) -> "
                        "9/32 escape tally -> back to the X-ray of the next eel (loop)",
              new_chars="Japanese eel (slim, olive back, pale belly, big eyes, wriggle wave, tail-first crawl), dark sleeper fish (chunky mottled goby-like, "
                        "big mouth, opening gill cover, X-ray cut-away with oesophagus + stomach + gill slit), X-ray monitor frame, EXIT sign, mission stopwatch, 32-eel tally grid")
