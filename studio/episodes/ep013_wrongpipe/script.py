"""EP13 Wrong pipe: character drama (soap opera) starring the epiglottis as a railway switch operator. Lines: (id, text, delivery note)."""
TITLE = "Your Throat Has a Secret Trapdoor! 😵"
FORMAT = "Character drama (soap-opera episode at a railway junction)"
LINES = [
 ("L1", "One crumb, two tunnels, one tiny trapdoor. Which way?", "Breathless soap-opera tease, a dramatic hush; lift on 'Which way?'"),
 ("L2", "Deep in your throat, air and food share one hallway.", "Warm, intimate, setting the stage like 'previously on'."),
 ("L3", "Guarding the fork: the epiglottis, a loyal little flap.", "Fond, proud of her heroine; a smile on 'loyal little flap'."),
 ("L4", "Every swallow, she swings down and covers the airway.", "Admiring, steady rhythm, a touch of romance."),
 ("L5", "For a moment, your breathing pauses. Safe!", "Hushed suspense on 'pauses', a light relieved smile on 'Safe!'"),
 ("L6", "But tonight... somebody tells a joke.", "Big melodramatic turn, slow and ominous, a gasp before 'joke'."),
 ("L7", "You laugh mid-bite. She's a beat too late!", "Scandalised, quicker, real drama in the voice."),
 ("L8", "The crumb rolls toward the wrong tunnel!", "Clutching-pearls alarm, but playful."),
 ("L9", "Alarm bells! Cough! The crumb shoots right back out.", "Fast and thrilling, then triumphant relief."),
 ("L10", "Back on the food track. Gulp!", "Warm relief, a satisfied, playful 'Gulp!'"),
 ("L11", "She does this hundreds of times a day.", "Tender admiration, slower, like the closing scene."),
 ("L12", "And here comes the next crumb...", "Soft cliffhanger whisper, flowing back into the first line."),
]

# Voice performance for THIS episode only (never reuse a previous persona: EP06 sports commentator, EP07 pond naturalist,
# EP08 campfire storyteller, EP09 heist crew boss, EP10 beach lifeguard, EP12 game-show host).
PERSONA = """A woman narrating a warm, dramatic daytime soap opera: velvet voice, heart on her sleeve, savouring every twist and
gasp, but with a knowing smile because the drama is about a crumb. Natural and conversational, with breath and real feeling;
never an announcer, never a movie-trailer voice, never a cartoon, never shouting."""
SCENE = """A cosy evening episode of 'The Throat', a little soap opera set at a railway junction inside someone's throat.
She tells the viewers about the heroine, a loyal little switch operator, then the big twist at dinner when someone laughs,
the alarm, the rescue, and a soft cliffhanger ending that leads straight back to the start."""
NOTES = """Pace: brisk, about 185 words per minute overall (the whole piece must fit in about 31 seconds); pauses are beats, never stops,
except one short dramatic beat after 'But tonight...'.
'One crumb, two tunnels, one tiny trapdoor' is a breathless, building tease. 'epiglottis' is said clearly: ep-ih-GLOT-iss.
'Cough!' is quick and bright, like a sound effect in a story, never a real cough. 'Gulp!' is short and playful.
'hundreds of times a day' is tender and impressed. Vary pitch and energy line to line like real conversation; no sing-song rhythm.
The last line is a soft, teasing cliffhanger."""
TAGS = {"L1": "breathless tease", "L2": "warm, intimate", "L3": "fond, proud", "L4": "admiring", "L5": "hushed, then relieved",
        "L6": "melodramatic turn", "L7": "scandalised", "L8": "playful alarm", "L9": "thrilling, then relieved", "L10": "warm relief",
        "L11": "tender", "L12": "soft cliffhanger"}
MAX_PAUSE = 0.38
MUST_SAY = {"L1": ["crumb", "tunnels", "trapdoor"], "L2": ["air", "food", "hallway"], "L3": ["epiglottis", "flap"], "L4": ["swallow", "airway"],
            "L5": ["breathing", "pauses", "safe"], "L6": ["tonight", "joke"], "L7": ["laugh", "late"], "L8": ["wrong", "tunnel"],
            "L9": ["alarm", "cough", "back"], "L10": ["food", "track", "gulp"], "L11": ["hundreds", "day"], "L12": ["next", "crumb"]}
WHOLE_VO = True
UNIQUE = dict(format="Character drama (soap-opera episode at a railway junction)",
              persona="warm, dramatic daytime soap-opera narrator",
              palette="rose-pink throat tunnels + brass/gold railway signals and lamps, plum shadows",
              music="C minor 80 bpm melodrama: piano arpeggios + solo cello, dramatic chord stabs at the twist",
              signature_sfx="brass railway switch clunk + signal bell alarm + whooshing cough gust",
              structure="cold-open wrong-way moment -> map of the junction -> heroine intro -> routine swallow -> joke twist -> wrong tunnel -> alarm + cough rescue -> food track gulp -> 500+ tally -> next crumb",
              new_chars="epiglottis switch operator (flap with conductor cap and lever), crumb passenger, throat railway junction with FOOD/AIR signals, laughing-mouth silhouette")
