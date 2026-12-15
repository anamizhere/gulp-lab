"""EP15 Flamingo: nature's slowest makeover (grey chick -> pink adult, then the parents fade). Lines: (id, text, delivery note)."""
TITLE = "Flamingos Aren't Born Pink! 🦩"
FORMAT = "Transformation (before -> after): a makeover show with BEFORE/AFTER photos and a makeover meter"
LINES = [
 ("L1", "Flamingos aren't born pink. So how?", "Bright, curious, a little conspiratorial; a real question to the viewer."),
 ("L2", "Welcome to nature's slowest makeover!", "Warm, sunny show welcome, big smile."),
 ("L3", "Our star: a fluffy grey chick.", "Affectionate, presenting the contestant."),
 ("L4", "Step one: dinner, upside down.", "Playful, a tiny laugh at 'upside down'."),
 ("L5", "The beak is a sieve; the tongue pumps water.", "Quick, clear, impressed, like a beauty secret."),
 ("L6", "Water out, shrimp and algae in.", "Rhythmic out/in, then a short delighted 'Gulp!'"),
 ("L7", "Packed with pigments, like carrots.", "Confiding the secret ingredient."),
 ("L8", "Feather by feather, it turns pink over years!", "Building wonder, proud reveal."),
 ("L9", "Plot twist: the parents fade!", "The twist: a gasp in the voice, still fun."),
 ("L10", "Their pink becomes red milk for the chick.", "Tender, impressed by the parents."),
 ("L11", "By season's end, they're almost white!", "Mock-shocked, a laugh behind it."),
 ("L12", "Don't worry, they eat it back.", "Soothing and cheeky; flows straight into the opening line."),
]

# Voice performance for THIS episode only (EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller, EP09 heist boss,
# EP10 lifeguard, EP11 theme-park guide, EP12 late-night game-show host, EP13 soap narrator, EP14 late-night radio mystery host: never reuse).
PERSONA = """A calm, friendly salon stylist doing a makeover segment, talking to one viewer as if they were in the chair: relaxed,
warm, quietly amused, a little dry. Low-key and intimate, close to the mic, like a real person chatting while she works.
Never a host voice, never an announcer, never bubbly or sing-song, never a cartoon, never shouting."""
SCENE = """Quiet morning at a pink-and-turquoise salt lagoon. She sits on the shore with a cup of tea, chatting softly about a fluffy
grey flamingo chick's 'makeover', sharing the beauty secrets one by one like gossip, a small dry 'huh' at the twist, then
reassuring the viewer and circling back to the opening question."""
NOTES = """Pace: unhurried, natural conversational speed (about 175 words per minute); the whole piece fits in about 27 seconds (it is only 75 words). Never rushed, never clipped; no lingering either.
Between lines only a tiny breath (under a quarter of a second, never a full pause); keep it flowing like one thought.
Natural, mostly level pitch: small rises and falls only, like ordinary speech. No exaggerated pitch swoops, no performed excitement.
Crisp consonants: 'sieve', 'shrimp and algae', 'pigments', 'carrots', 'fade', 'almost white' must be clear.
'So how?' is a plain, genuine question. After 'shrimp and algae in.' leave a small beat (half a second) for a swallow sound. 'Plot twist' is dry and understated.
The last line is gently amused and leads straight back into 'Flamingos aren't born pink.'"""
TAGS = {"L1": "plain, genuine question", "L2": "relaxed welcome", "L3": "fond", "L4": "dry amusement", "L5": "sharing a secret", "L6": "easy rhythm",
        "L7": "confiding", "L8": "quiet wonder", "L9": "dry, understated", "L10": "tender", "L11": "wry", "L12": "soothing, gently amused"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["flamingos", "born", "pink"], "L2": ["makeover"], "L3": ["fluffy", "grey", "chick"], "L4": ["dinner", "upside"],
            "L5": ["beak", "sieve", "tongue", "water"], "L6": ["shrimp", "algae"], "L7": ["pigments", "carrots"],
            "L8": ["feather", "years"], "L9": ["twist", "parents", "fade"], "L10": ["red", "milk", "chick"], "L11": ["almost", "white"],
            "L12": ["worry", "eat"]}
WHOLE_VO = True
CAPTIONS = False
UNIQUE = dict(format="Transformation (before -> after): makeover show, BEFORE/AFTER photo frames + makeover meter, then a reverse makeover",
              persona="calm salon stylist chatting at a salt lagoon (relaxed, warm, dry humour)",
              palette="pastel flamingo pink + lagoon turquoise + salt-flat white, sunrise peach sky, coral accents",
              music="Bb major 112 bpm ukulele/nylon-guitar strum + glockenspiel + soft kick",
              signature_sfx="camera-shutter flash 'snap' + glitter-shimmer sweep + rubbery piston-tongue pump squelch",
              structure="cold-open chick beside upside-down pink adult -> show title sparkle -> BEFORE photo snap -> head flips upside down -> beak cut-away: sieve + piston tongue, water out / shrimp in, GULP -> pigment dots + carrot -> makeover meter fills, chick grows pink over 2-3 years -> PLOT TWIST: parents fade -> red crop milk, ring on milk -> AFTER photo almost white -> parent eats, pink refills -> back to the opening (loop)",
              new_chars="flamingo adult (S-neck, hooked beak, pink-to-white tint), fluffy grey flamingo chick, brine shrimp, algae specks, beak cut-away (lamellae comb + piston tongue), carrot, makeover meter, instant-photo frame")
