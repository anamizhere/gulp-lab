"""EP12 Giant anteater: eating contest with a live game-show scoreboard. Lines: (id, text, delivery note)."""
TITLE = "This Animal Eats 30,000 Ants With No Teeth! 🐜"
FORMAT = "Eating contest (game-show scoreboard counter)"
LINES = [
 ("L1", "Zero teeth, thirty thousand ants a day. How?", "Big grin, a showman's tease; 'How?' lifted, inviting."),
 ("L2", "Welcome to the giant anteater's eating contest!", "Game-show host welcome, warm and bright, a smile you can hear."),
 ("L3", "Its secret weapon: a sticky tongue, two feet long!", "A little conspiratorial on 'secret weapon', then a delighted, punchy reveal."),
 ("L4", "It flicks up to a hundred and fifty times a minute!", "Speeding up with excitement, like a lightning round."),
 ("L5", "Every flick comes back loaded with ants.", "Impressed, quick and clear."),
 ("L6", "But wait... the ants bite back!", "Sudden drama, a playful gasp on 'bite back'."),
 ("L7", "After about a minute, it leaves the nest standing.", "Fair-play referee, calm and kind, a small smile."),
 ("L8", "Next nest, next minute... the score keeps climbing!", "Energy building again, rhythmic."),
 ("L9", "No teeth? Its stomach does the chewing!", "Confiding the big secret, then triumphant."),
 ("L10", "Grind, grind... thirty thousand! Gulp!", "Quick suspense, then a victorious, playful 'Gulp!'"),
 ("L11", "Tomorrow? Back to zero.", "Soft, warm sign-off with a wink, flowing back into the first line."),
]

# Voice performance for THIS episode only (never reuse a previous persona: EP06 sports commentator, EP07 pond naturalist,
# EP08 campfire storyteller, EP09 heist crew boss, EP10 beach lifeguard).
PERSONA = """A woman hosting a glittery evening game show: an eating contest under stage lights in the savanna. Charming,
quick-witted and a little over the top, the way a great host enjoys her own show, with a sparkle and a grin in every line.
Natural and conversational, with breath and real laughter in the voice; never an announcer, never a movie-trailer voice, never a cartoon, never shouting."""
SCENE = """Night-time on the savanna, a live studio audience around a glowing scoreboard. The champion, a giant anteater, is at work
on a termite mound while she talks the viewers through the round, leaning into the drama, then signs off softly as the lights dim."""
NOTES = """Pace: quick and lively, about 200 words per minute: a game-show lightning round. The whole piece MUST fit in 28 seconds.
Pauses are tiny beats (a quarter of a second), never stops; keep the energy rolling from line to line.
Numbers are the stars: 'thirty thousand', 'two feet long', 'a hundred and fifty times a minute' are clear and proud.
'But wait... the ants bite back!' is a playful plot twist, not scary. 'Grind, grind...' builds suspense, 'thirty thousand!' is the win,
'Gulp!' quick and playful. Never drag a word out for effect. Vary pitch and energy line to line like real conversation; no sing-song rhythm. The last line is soft and teasing."""
TAGS = {"L1": "teasing grin", "L2": "warm welcome", "L3": "sly, then delighted", "L4": "excited, faster", "L5": "impressed", "L6": "playful gasp",
        "L7": "calm, kind", "L8": "building", "L9": "confiding, then triumphant", "L10": "suspense, then victorious", "L11": "softly, with a wink"}
MAX_PAUSE = 0.35
MUST_SAY = {"L1": ["zero", "teeth", "thirty", "thousand"], "L2": ["anteaters", "contest"], "L3": ["weapon", "sticky", "tongue", "two", "feet"],
            "L4": ["hundred", "fifty", "minute"], "L5": ["flick", "ants"], "L6": ["bite"], "L7": ["minute", "nest", "standing"], "L8": ["score"],
            "L9": ["stomach", "chewing"], "L10": ["grind", "thirty", "thousand", "gulp"], "L11": ["tomorrow", "zero"]}
WHOLE_VO = True
UNIQUE = dict(format="Eating contest (game-show scoreboard counter)", persona="over-the-top evening game-show host running an eating contest",
              palette="savanna night stage: indigo sky + ochre grass + termite-mound orange, gold marquee bulbs, magenta spotlights",
              music="Bb major 132 bpm brass stabs + slap bass + handclaps (game-show funk)",
              signature_sfx="split-flap scoreboard flutter + rapid tongue flick-slurp + contest buzzer/air-horn-style synth stinger",
              structure="cold-open tongue flick -> scoreboard rolls a day -> contest welcome -> tongue tape-measure slam -> flick meter -> ants bite back twist -> 1:00 clock + nest left standing -> next-nest montage -> GULP-CAM stomach grinder -> 30,000 confetti -> overnight reset to zero",
              new_chars="giant anteater (side view, tongue, claws, bushy tail), worker ants (angry biters), termite mound, split-flap marquee scoreboard, applause-style flick meter, game-show clock, measuring tape, stomach grinder (GULP-CAM)")
