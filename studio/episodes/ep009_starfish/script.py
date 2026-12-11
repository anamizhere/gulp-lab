"""EP09 Starfish: heist ('cracking the safe'). Lines: (id, text, delivery note)."""
TITLE = "This Starfish Puts Its Stomach Inside Its Food! 😨"
FORMAT = "Heist / mission (cracking the safe)"
LINES = [
 ("L1", "A starfish is robbing this clam. With its stomach?", "Sly, low, amused; a real question on 'stomach?'."),
 ("L2", "The target: a clam, locked tight like a safe.", "Crew boss at the blueprint, cool and precise."),
 ("L3", "The crew: hundreds of tube feet. Pull!", "Matter-of-fact, then a crisp command on 'Pull!'."),
 ("L4", "The clam holds tight. The starfish holds tighter.", "Dry, a little smug; a beat between the sentences."),
 ("L5", "Its muscle gets tired... and the safe cracks open.", "Slow tension, then a quiet thrill on 'cracks open'."),
 ("L6", "One millimeter is all it needs.", "Impressed whisper, leaning in; 'one millimeter' clear."),
 ("L7", "Now the twist: the starfish has two stomachs...", "Conspiratorial reveal, slower; savour 'two stomachs'."),
 ("L8", "and pushes one out, into the shell!", "Faster, delighted disbelief."),
 ("L9", "It digests the clam inside its own shell.", "Wicked grin in the voice, smooth."),
 ("L10", "Then it slurps its stomach back in. Gulp!", "Playful; a quick satisfied 'Gulp!', not shouted."),
 ("L11", "Empty shell. Clean getaway. Who's the next target?", "Cool, easy wrap-up; light lift on the last question."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller).
PERSONA = """A heist-movie crew boss: a quick-talking, witty woman walking her crew through the plan at a table full of blueprints.
Cool, confident and dry, with a sly smile and the odd conspiratorial whisper. Natural and conversational, with breath;
never an announcer, never a movie-trailer voice, never a cartoon."""
SCENE = """Late at night in a dim harbour warehouse, a lamp over the blueprints of a clam 'safe'. She briefs the crew in a low voice,
enjoys the clever bits, and lands the payoff with a quick playful 'Gulp!' before calmly naming the next target."""
NOTES = """Pace: QUICK and snappy, about 200 words per minute overall: the whole piece must fit in 27 seconds. Time is short in a heist briefing: keep moving.
Pauses are tiny beats (a quick breath at most), never long stops; no dramatic silences between lines.
Short labels like 'The target:' and 'The crew:' are crisp briefing beats. 'Pull!' is a crisp command, not a shout.
'one millimeter' and 'two stomachs' are clear and savoured. 'Gulp!' is spoken as a clear, crisp WORD (G-U-L-P, hard G and P), quick and playful: never a swallowing noise.
Vary pitch and energy line to line like real conversation; no sing-song rhythm. The last line is cool and easy, with a light lift."""
TAGS = {"L1": "sly", "L2": "cool briefing", "L3": "crisp command", "L4": "dry, smug", "L5": "tense, then thrilled",
        "L6": "impressed whisper", "L7": "conspiratorial", "L8": "delighted", "L9": "wicked grin", "L10": "playful", "L11": "cool, easy"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.26   # 11 Dec: first takes ran 40-42 s with many 0.4 s pauses; cap dead air (no time-stretch)
MUST_SAY = {"L1": ["starfish", "clam", "stomach"], "L2": ["target", "safe"], "L3": ["crew", "tube", "feet", "pull"], "L4": ["tighter"],
            "L5": ["muscle", "tired", "cracks"], "L6": ["millimeter"], "L7": ["twist", "two", "stomachs"], "L8": ["shell"],
            "L9": ["digests", "clam"], "L10": ["slurps", "gulp"], "L11": ["empty", "getaway", "target"]}
WHOLE_VO = True
UNIQUE = dict(format="Heist / mission (cracking the safe)", persona="heist-movie crew boss briefing her crew over blueprints",
              palette="midnight harbour heist: deep navy + blueprint cyan, coral-orange starfish, pearl-cream clam, laser red",
              music="E minor 100 bpm walking pizzicato upright bass + brushed snare + muted vibraphone stabs (heist jazz)",
              signature_sfx="safe-dial tumbler clicks + suction-cup tube-foot pops + wet stomach slurp",
              structure="cold-open stomach in the crack -> blueprint briefing (target, crew) -> tug-of-war with fatigue meter -> crack slam -> two-stomach twist -> GULP-CAM inside the safe -> slurp back -> empty-shell getaway",
              new_chars="starfish (5 arms, tube feet, eyes, everting stomach), clam (eyes, adductor muscle), blueprint board, fatigue meter, safe dial, laser grid")
