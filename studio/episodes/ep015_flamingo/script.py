"""EP15 Flamingo: nature's slowest makeover (grey chick -> pink adult, then the parents fade). Lines: (id, text, delivery note)."""
TITLE = "Flamingos Aren't Born Pink! 🦩"
FORMAT = "Transformation (before -> after): a makeover show with BEFORE/AFTER photos and a makeover meter"
LINES = [
 ("L1", "Flamingos aren't born pink. So where's it from?", "Bright, curious, a little conspiratorial; a real question to the viewer."),
 ("L2", "Welcome to nature's slowest makeover!", "Warm, sunny show welcome, big smile."),
 ("L3", "Our star: a fluffy grey chick.", "Affectionate, presenting the contestant."),
 ("L4", "Step one: eat dinner upside down.", "Playful, a tiny laugh at 'upside down'."),
 ("L5", "The beak is a sieve; the tongue pumps water.", "Quick, clear, impressed, like a beauty secret."),
 ("L6", "Out goes water, in go tiny shrimp and algae. Gulp!", "Rhythmic out/in, then a short delighted 'Gulp!'"),
 ("L7", "They're full of pink-orange pigments, like carrots.", "Confiding the secret ingredient."),
 ("L8", "Feather by feather, it turns pink. It takes years!", "Building wonder, proud reveal."),
 ("L9", "But plot twist: the parents start to fade!", "The twist: a gasp in the voice, still fun."),
 ("L10", "Their pink goes into bright red milk for the chick.", "Tender, impressed by the parents."),
 ("L11", "By season's end, they're almost white!", "Mock-shocked, a laugh behind it."),
 ("L12", "Don't worry, they eat it back. After all...", "Soothing and cheeky; trails into the opening line."),
]

# Voice performance for THIS episode only (EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller, EP09 heist boss,
# EP10 lifeguard, EP11 theme-park guide, EP12 late-night game-show host, EP13 soap narrator, EP14 late-night radio mystery host: never reuse).
PERSONA = """A cheerful daytime makeover-show host, filming outdoors on a sunny salt lagoon: warm, upbeat and kind, delighted by her
contestant like a favourite friend. Smiles you can hear, light playful teasing, quick natural rhythm with small breaths.
A real conversational voice; never an announcer, never a shopping-channel pitch, never a cartoon, never shouting."""
SCENE = """Bright morning at a pink-and-turquoise salt lagoon. She walks along the shore with a camera crew, introducing a fluffy grey
flamingo chick as today's makeover star, revealing the beauty secrets one by one, gasping playfully at the twist, then reassuring
the viewers and circling back to the opening question."""
NOTES = """Pace: lively and flowing, about 190 words per minute; the whole piece MUST fit in about 30 seconds.
Pauses are short beats (under a third of a second); only the '...' at the very end gets a slightly longer trailing beat.
Crisp consonants: 'sieve', 'shrimp and algae', 'pigments', 'carrots', 'fade', 'crop', 'almost white' must be clear.
'Gulp!' is short and playful, not shouted. 'It takes years!' is a proud reveal. 'plot twist' is a fun gasp, not scary.
Vary pitch and energy line to line like real conversation; no sing-song rhythm, no over-stressing every word.
The last line is soft and cheeky and leads straight back into 'Flamingos aren't born pink.'"""
TAGS = {"L1": "curious", "L2": "sunny welcome", "L3": "affectionate", "L4": "playful", "L5": "beauty secret", "L6": "rhythmic, then delighted",
        "L7": "confiding", "L8": "building, proud", "L9": "playful gasp", "L10": "tender", "L11": "mock-shocked", "L12": "soothing, cheeky"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["flamingos", "born", "pink"], "L2": ["makeover"], "L3": ["fluffy", "grey", "chick"], "L4": ["dinner", "upside"],
            "L5": ["beak", "sieve", "tongue", "water"], "L6": ["shrimp", "algae", "gulp"], "L7": ["pigments", "carrots"],
            "L8": ["feather", "years"], "L9": ["twist", "parents", "fade"], "L10": ["red", "milk", "chick"], "L11": ["almost", "white"],
            "L12": ["worry", "eat"]}
WHOLE_VO = True
CAPTIONS = False
UNIQUE = dict(format="Transformation (before -> after): makeover show, BEFORE/AFTER photo frames + makeover meter, then a reverse makeover",
              persona="cheerful outdoor makeover-show host at a salt lagoon (warm, upbeat, kind teasing)",
              palette="pastel flamingo pink + lagoon turquoise + salt-flat white, sunrise peach sky, coral accents",
              music="Bb major 112 bpm ukulele/nylon-guitar strum + glockenspiel + soft kick",
              signature_sfx="camera-shutter flash 'snap' + glitter-shimmer sweep + rubbery piston-tongue pump squelch",
              structure="cold-open chick beside upside-down pink adult -> show title sparkle -> BEFORE photo snap -> head flips upside down -> beak cut-away: sieve + piston tongue, water out / shrimp in, GULP -> pigment dots + carrot -> makeover meter fills, chick grows pink over 2-3 years -> PLOT TWIST: parents fade -> red crop milk, ring on milk -> AFTER photo almost white -> parent eats, pink refills -> back to the opening (loop)",
              new_chars="flamingo adult (S-neck, hooked beak, pink-to-white tint), fluffy grey flamingo chick, brine shrimp, algae specks, beak cut-away (lamellae comb + piston tongue), carrot, makeover meter, instant-photo frame")
