"""EP19 Pill journey: GULP-CAM POV journey (ride along with a capsule from the throat to the bloodstream), told by a calm
night-shift flight controller talking a trainee through the capsule's 'descent' on her screens. Lines: (id, text, delivery note)."""
TITLE = "What Happens to a Pill After You Swallow It? 💊"
FORMAT = "GULP-CAM POV journey (capsule descent tracked like a quiet mission-control night shift: telemetry HUD, route map, checkpoints)"
LINES = [
 ("L1", "You swallowed this capsule. Where does it go?", "Calm, curious, leaning in to the screen; 'go?' is a soft real question."),
 ("L2", "Muscle waves squeeze it down to your stomach.", "Easy and steady, following it on the screen."),
 ("L3", "There, the shell breaks open and the medicine dissolves.", "Gently interested, unhurried but brisk."),
 ("L4", "But most of it doesn't soak in here.", "A small knowing turn, quiet."),
 ("L5", "It slides on into the small intestine,", "Flowing straight on, no stop at the comma."),
 ("L6", "where a velvety lining soaks it up.", "Warm, a little fond."),
 ("L7", "That lining is about thirty square metres!", "Quietly amazed, clear on the number, never shouted."),
 ("L8", "From there, the blood takes it to your liver first.", "Calm twist, a touch of surprise on 'liver first'."),
 ("L9", "The liver changes some. The rest tours your body.", "Matter-of-fact, then easy and warm."),
 ("L10", "All from one little gulp.", "Soft and warm, a smile; flows straight back into the first line."),
]

# Voice performance for THIS episode only (never reuse: EP06 sports commentator, EP07 pond naturalist, EP08 campfire storyteller,
# EP09 heist boss, EP10 lifeguard, EP11 tour guide, EP12 game-show host, EP13 soap narrator, EP14 radio host, EP15 stylist,
# EP16 arcade owner, EP17 forest ranger, EP18 aquarium keeper).
PERSONA = """A calm, kind flight controller in her thirties on a quiet night shift, sitting beside a trainee in front of glowing
screens that track a tiny capsule on its way through the body. Unflappable, warm, a little amused, talking like a real person
to someone right next to her: relaxed, conversational, natural breaths. Never a presenter voice, never a radio announcer,
never robotic, never theatrical, never childish, never a doctor giving advice."""
SCENE = """3 AM in a dim control room, soft beeps, cold coffee. On the big screen a capsule's route is drawn through the body.
She talks her trainee through each checkpoint as the capsule passes it, then smiles as the replay starts again."""
NOTES = """Pace: EASY but BRISK, about 185 words per minute; the whole piece MUST fit in 27 seconds.
Pauses between lines are short (under a quarter of a second), never dramatic stops; calm does NOT mean slow.
Natural, relaxed conversational delivery with real breaths; vary pitch a little line to line like real speech, no sing-song.
Crisp consonants on 'capsule', 'squeeze', 'dissolves', 'velvety', 'thirty square metres', 'liver'.
No radio-speak, no sound effects, no whispering, no dramatic movie voice. The last line is warm and quiet."""
TAGS = {"L1": "calm curiosity", "L2": "steady", "L3": "gently interested", "L4": "knowing turn", "L5": "flowing on",
        "L6": "fond", "L7": "quietly amazed", "L8": "calm twist", "L9": "matter-of-fact, warm", "L10": "soft smile"}
MAX_PAUSE = 0.35
TAKE_MAX_PAUSE = 0.36
MUST_SAY = {"L1": ["swallowed", "capsule"], "L2": ["muscle", "stomach"], "L3": ["shell", "dissolves"], "L4": ["most", "soak"],
            "L5": ["small", "intestine"], "L6": ["lining", "soaks"], "L7": ["thirty", "square"], "L8": ["blood", "liver", "first"],
            "L9": ["liver", "rest", "body"], "L10": ["little", "gulp"]}
WHOLE_VO = True
UNIQUE = dict(format="GULP-CAM POV journey: ride along with a capsule, tracked on a night-shift mission-control HUD (altimeter, checkpoints, route map)",
              persona="calm night-shift flight controller talking a trainee through a capsule's descent",
              palette="deep wine-red/magenta body tunnels + mission-control amber and mint telemetry, capsule in coral + cream, liver in plum-brown",
              music="D major 92 bpm soft Rhodes electric piano + warm synth pad + brushed shaker (calm night-shift groove)",
              signature_sfx="two-tone telemetry chirp at each checkpoint + capsule-shell fizz + liver scanner sweep",
              structure="cold-open GULP-CAM: capsule mid-fall down the throat, HUD altimeter spinning -> squeeze rings (peristalsis wave) -> stomach "
                        "splashdown, shell fizzes open, powder cloud -> absorbed gauge barely moves (re-hook) -> slide through the stomach exit into the "
                        "small intestine -> velvet lining zoom (red ring on one villus) -> 30 m2 slam with a floor-plan grid -> twist: route map "
                        "re-routes to the LIVER first, checkpoint gate -> liver scanner changes some particles -> rest spreads through a body map -> "
                        "new capsule gulp (GULP sting) -> loop",
              new_chars="generic two-tone capsule (coral + cream halves, face, rim light, shell crack + fizz open), medicine particle sprites, "
                        "liver checkpoint (plum-brown lobes with a scanner gate), velvet villus carpet; mission HUD (altimeter, absorbed gauge, checkpoint "
                        "chips), body route map, 30 m2 floor-plan grid")
