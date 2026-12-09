"""EP11 Water journey: GULP-CAM POV (a droplet submarine's guided tour from throat to kidneys). Lines: (id, text, delivery note)."""
TITLE = "Water Hits Your Blood Faster Than You Think! 💧"
FORMAT = "GULP-CAM POV journey (droplet submarine tour)"
LINES = [
 ("L1", "This sip reaches your blood in minutes. How?", "Bright, excited, a real question on 'How?'"),
 ("L2", "All aboard, droplet! Down the throat we slide!", "Tour-guide welcome, then a happy whee as we drop."),
 ("L3", "Splash through the stomach... and keep going!", "Quick, playful, waving the passengers on."),
 ("L4", "Small intestine ahead: a forest of tiny fingers!", "Awed, pointing out the window."),
 ("L5", "These little fingers soak up most of the water.", "Cosy, explaining, a smile."),
 ("L6", "Whoosh! Into the bloodstream, in just minutes.", "Thrilled rush on 'Whoosh!', proud on 'minutes'."),
 ("L7", "Next stop: the kidneys, your water filters.", "Announcing the stop, crisp and cheerful."),
 ("L8", "They filter about a hundred and eighty liters a day!", "Big amazed number, savoured."),
 ("L9", "Surprise: almost all of it goes right back in!", "Leaning in, delighted reveal."),
 ("L10", "Only a liter or two leaves... as pee!", "Cheeky little laugh in the voice on 'pee'."),
 ("L11", "Tour over? Nope. Here comes a new sip... Gulp!", "Teasing, then a quick playful 'Gulp!' that flows back to the start."),
]
# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist crew boss, EP10 beach lifeguard, EP12 game-show host).
PERSONA = """An excited theme-park tour guide piloting a tiny submarine shaped like a water droplet, talking to her passengers
over the cabin speaker. Warm, bubbly and genuinely thrilled by every stop, with breath and quick smiles; she points things out
like a real guide. Natural and conversational; never an announcer, never a trailer voice, never a cartoon or a kids'-TV voice."""
SCENE = """Inside the human body on a glowing water-ride tour: the droplet sub slides down the throat, splashes through the stomach,
cruises a forest of villi, zooms into the bloodstream and docks at the kidney filter station. She calls each stop, gasps at the big number,
giggles at the pee joke, then lands a quick playful 'Gulp!' as the next sip arrives."""
NOTES = """Pace: brisk and bouncy, about 185 words per minute overall (the whole piece must fit in about 30 seconds); pauses are beats, never stops.
'a hundred and eighty liters' is clear and amazed. 'Surprise:' is a delighted reveal. 'pee' is cheeky, never crude.
'Whoosh!' and 'Gulp!' are quick and playful, not shouted.
Vary pitch and energy line to line like real conversation; no sing-song rhythm. The last line is teasing and flows back into the first."""
TAGS = {"L1": "excited", "L2": "welcoming, then whee", "L3": "playful", "L4": "awed", "L5": "cosy", "L6": "thrilled",
        "L7": "announcing", "L8": "amazed", "L9": "delighted reveal", "L10": "cheeky", "L11": "teasing, then playful"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["sip", "blood", "minutes"], "L2": ["throat"], "L3": ["stomach"], "L4": ["intestine", "forest", "fingers"],
            "L5": ["fingers", "water"], "L6": ["bloodstream", "minutes"], "L7": ["kidneys", "filters"], "L8": ["hundred", "eighty", "liters"],
            "L9": ["surprise", "back"], "L10": ["liter", "two", "pee"], "L11": ["sip", "gulp"]}
WHOLE_VO = True
UNIQUE = dict(format="GULP-CAM POV journey (droplet submarine tour)", persona="excited theme-park tour guide piloting a tiny droplet submarine",
              palette="inside the body: crimson/coral tunnels + glowing aqua droplet sub + rose villi forest + plum kidney station",
              music="E major 124 bpm marimba + synth bass + shaker (water-ride tour)",
              signature_sfx="submarine sonar ping at each stop + waterslide glide whoosh + kidney sieve trickle",
              structure="cold-open throat slide -> stomach splash -> villi forest soak -> bloodstream whoosh -> kidney station number slam -> boomerang twist (back in) -> exit joke -> new sip gulp loop",
              new_chars="droplet submarine pilot (dome, periscope, propeller), villi forest, red blood cell traffic, kidney filter station, route map with stop pins")
