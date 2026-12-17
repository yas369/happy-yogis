"""Three pose posts written 17 December 2026 at yas's request: one idea per
class photo (ima45 legs up the wall, ima46 wall chair pose, ima44 savasana),
aimed at readers in Tambaram, Perungalathur and Selaiyur.

Rules kept on purpose:
- The photos were taken in the Park 63 room, which is for Park 63 residents
  only. The posts treat them as class photos and send readers to SSM Nagar
  (open to everyone) or online, never to Park 63.
- Area names sit in the body and link to the existing area pages. The titles
  are about the pose, so these posts do not compete with those pages for
  "yoga in Tambaram" style searches.
- Only site facts: SSM Nagar batch times (content.BATCHES), the 2-day trial,
  the monthly plans (linked, not repeated at length), "chair and wall support"
  from the seniors class, every batch ending with a few minutes lying still.
- Benefits stay modest ("many people find", "works the thighs"), each pose
  carries who should check with a doctor first, and the shared health note
  sits at the foot of every post.
"""

LINK = 'class="text-blue font-medium hover:underline"'
RS = "&#8377;"


def a(href, text):
    return f'<a href="{href}" {LINK}>{text}</a>'


def join_us(para, bullets, lead):
    """The shared closing section: SSM Nagar or online, the trial, the plans."""
    return (para(lead,
                 "SSM Nagar is in New Perungalathur, near Perungalathur railway "
                 "station: one stop from Tambaram on the Chengalpattu line, or a "
                 "straight run down the GST Road. It is open to everyone. If the "
                 "drive is not worth it, every batch is also taught online, and you "
                 "can move between online and SSM Nagar as your week allows.")
            + bullets("<strong>5:30 am</strong> &mdash; 45 minutes, done before the day starts",
                      "<strong>6:15 am</strong> &mdash; our busiest hour, mixed ages and abilities",
                      "<strong>10:00 am</strong> &mdash; women only",
                      "<strong>5:00 pm</strong> &mdash; the evening batch")
            + para(f"Plans are monthly, five classes a week: {RS}1,799 per person, "
                   f"{RS}3,449 for two from the same home, or {RS}5,099 for three. See them in "
                   + a("/#plans", "the plans section") + ". Before you decide, "
                   "there is a 2-day trial: message us on WhatsApp and we will book "
                   "you into a batch. Coming from further out? "
                   + a("yoga-classes-tambaram.html", "Yoga classes near Tambaram")
                   + " and " + a("yoga-classes-perungalathur.html",
                                  "yoga classes in Perungalathur")
                   + " have the directions."))


def make(para, bullets, photo):
    legs = {
        "slug": "legs-up-the-wall-pose-after-gst-road-traffic.html",
        "date": "2026-12-17",
        "date_text": "17 December 2026",
        "title": "Legs up the wall pose after GST Road traffic",
        "meta": ("How to do legs up the wall pose (viparita karani) at home, who should "
                 "skip it, and where to learn it in Perungalathur or online. "
                 "Happy Yogis, Chennai."),
        "standfirst": ("You get home from Tambaram with your shoulders up by your ears. "
                       "Before you open the phone, lie down, put your legs up the wall "
                       "and give it ten minutes."),
        "photo": "ima45",
        "short": [
            "Lie on your back with your legs resting up a wall. That is the whole pose.",
            "Most people find it a simple way to slow down; it is rest, not a treatment.",
            "Skip it, or ask your doctor first, if you have glaucoma, uncontrolled blood pressure, a heart condition or are pregnant.",
        ],
        "body": [
            ("The commute nobody warns you about", para(
                "Anyone who drives or rides between Tambaram, Perungalathur and "
                "Selaiyur knows the GST Road at six in the evening: stop, start, horn, "
                "stop. You arrive home having sat still for an hour without resting "
                "for a minute of it.",
                "Legs up the wall, called viparita karani in yoga, is one of the "
                "simplest ways we know to change that. It needs no flexibility, no "
                "equipment and no warm-up. You lie down, you put your legs up, and you "
                "stay, which makes it an easy one to keep doing at home.")),

            ("How to do it", para(
                "Take a mat or a folded blanket to a clear bit of wall.")
             + bullets(
                "Sit sideways with one hip touching the wall.",
                "Lower your back to the floor and swing both legs up the wall in one "
                "movement. Shuffle closer or further until it feels easy.",
                "Let your legs rest against the wall with the knees soft. If the backs "
                "of your legs pull, move your hips a little away from the wall.",
                "Arms by your sides, palms up. Close your eyes if you like.",
                "Breathe through your nose and let each breath out be a little slower "
                "than the one before.",
                "Stay five to ten minutes. To come out, bend your knees, roll onto "
                "your side, and rest there for a few breaths before you sit up.")
             + para("A folded towel under the hips feels good to some people and not to "
                    "others. Try both.")),

            ("What it does, and what it does not", para(
                "Most people find it calming, and the reason is not mysterious: you "
                "are lying still, breathing slowly, with nothing to do. Tired legs "
                "after a day of standing or sitting usually feel lighter afterwards.",
                "It is not a cure for anything, and we would be wary of anyone who "
                "tells you it is. Think of it as ten minutes of real rest between the "
                "traffic and the rest of the evening.")),

            ("Who should check first", para(
                "Because your legs are above your heart, this is a gentle inversion. "
                "If you have glaucoma or another eye-pressure problem, blood pressure "
                "that is not under control, a heart condition, or you are pregnant, "
                "ask your doctor before you try it. Come down slowly if you feel "
                "dizzy, and stop if anything hurts.")),

            ("Learning it in class", join_us(
                para, bullets,
                "In class the wall gets used for a lot more than this, and a teacher "
                "can see when your hips are too close or your neck is tight. Every "
                "batch at our SSM Nagar centre ends with a few minutes of rest, and "
                "many of our regulars travel in from Tambaram and Selaiyur.")),
        ],
        "related": ("savasana-how-to-really-rest.html",
                    "Savasana: how to really rest after yoga",
                    "The last few minutes of every batch, and why lying still is harder than it looks."),
    }

    chair = {
        "slug": "wall-chair-pose-for-beginners-and-seniors.html",
        "date": "2026-12-17",
        "date_text": "17 December 2026",
        "title": "Wall chair pose for beginners and seniors",
        "meta": ("How to do a wall-supported chair pose safely and how long to hold it, "
                 "for beginners and seniors from Selaiyur, Tambaram and Perungalathur."),
        "standfirst": ("Your back against a wall, knees bent, arms reaching forward. It "
                       "looks easy for the first ten seconds. It is one of the plainest "
                       "ways to strengthen your legs without loading the knees too much."),
        "photo": "ima46",
        "short": [
            "Chair pose with your back against a wall: the wall takes care of balance, so you can work your legs.",
            "Start shallow and short, about 15 to 20 seconds, and build up.",
            "Keep breathing. With knee trouble or high blood pressure, ask your doctor first.",
        ],
        "body": [
            ("Why the wall helps", para(
                "Chair pose, utkatasana, asks you to sit back as if into a chair that "
                "is not there. On its own it is a balance and a strength pose at the "
                "same time, which is a lot to ask of a beginner or of someone in their "
                "sixties.",
                "Put your back against a wall and the balance part goes away. What "
                "is left is the strength part: the big muscles at the front of the "
                "thighs, and the hips, doing steady work. That is why our seniors' "
                "practice uses chair and wall support where it helps.")),

            ("How to do it", bullets(
                "Stand with your back to a wall and your feet about hip-width apart, "
                "a short step out from the wall.",
                "Press your back against the wall and slide down a little, as if "
                "starting to sit. Your knees should stay over your ankles, not past "
                "your toes. Move your feet further out if they drift forward.",
                "Go only as low as feels steady. For most beginners that is a gentle "
                "bend, nowhere near a right angle.",
                "Stretch both arms forward at shoulder height, palms facing each other.",
                "Breathe in and out through the nose. Do not hold your breath.",
                "Hold for 15 to 20 seconds, then slide back up the wall and shake your "
                "legs out. Rest, and repeat two or three times.")),

            ("Making it easier or harder", para(
                "Easier: stay higher up the wall, keep your hands on your thighs, or "
                "hold for fewer breaths. Harder: slide a little lower, hold a few "
                "breaths longer, or lift the arms beside your ears. Add time before "
                "you add depth.",
                "Your thighs should feel warm and tired. Your knees should not hurt. "
                "If they do, come up higher or stop.")),

            ("Who should check first", para(
                "If you have knee pain, a recent knee or hip injury, or blood pressure "
                "that is not under control, ask your doctor before you try this. Holding "
                "a pose still like this can push blood pressure up while you hold it, "
                "which is one more reason to keep breathing. If you feel dizzy or short of "
                "breath, come up and sit down.")),

            ("Learning it in class", join_us(
                para, bullets,
                "Most people who join us have never done yoga before, and many of "
                "our regulars travel in from Selaiyur and East and West Tambaram. In class a teacher watches where your knees go and changes "
                "the pose for you on the spot. The 6:15 am batch is the one with the "
                "widest mix of ages, from school children to retired members.")),
        ],
        "related": ("yoga-for-women-over-40.html",
                    "Yoga for women over 40: how to start gently",
                    "Where to begin when your body is not the one you had at 25."),
    }

    sav = {
        "slug": "savasana-how-to-really-rest.html",
        "date": "2026-12-17",
        "date_text": "17 December 2026",
        "title": "Savasana: how to really rest after yoga",
        "meta": ("How to do savasana (corpse pose) properly, why lying still is harder "
                 "than it looks, and how it ends every class at Happy Yogis, "
                 "Perungalathur. Online too."),
        "standfirst": ("It looks like the easy part: lie down and do nothing. Then the "
                       "mind starts listing everything you still have to do. A few "
                       "ways to make those minutes count."),
        "photo": "ima44",
        "short": [
            "Savasana, corpse pose, is lying flat and still at the end of a practice.",
            "Get comfortable first, then let the breath set its own pace.",
            "If lying flat on your back hurts, or you are later in pregnancy, lie on your side instead.",
        ],
        "body": [
            ("Why the easiest-looking pose is the hardest", para(
                "Every batch at Happy Yogis ends with a few minutes lying still. It is "
                "easy to treat it as the bit where the class is already over. It is "
                "not: it is where the practice settles.",
                "Lying down is easy. Staying still, without fidgeting, checking the "
                "time or planning dinner, is not. Savasana is practice at exactly that.")),

            ("How to set yourself up", bullets(
                "Lie on your back with your feet a little wider than your hips, and "
                "let them fall open.",
                "Arms a short way from your sides, palms up.",
                "If your lower back aches, bend your knees or put a rolled blanket "
                "under them.",
                "If your chin tips up, put a folded towel under your head.",
                "Cover yourself if the room is cool. People get cold quickly when "
                "they stop moving.")
             + para("Getting comfortable first matters. Most of the fidgeting in "
                    "savasana is the body fixing something you could have fixed before "
                    "you started.")),

            ("What to do with your mind", para(
                "Close your eyes and notice the floor under you: heels, calves, back, "
                "shoulders, the back of your head. Let each part feel heavy.",
                "Then leave the breath alone. Do not slow it down or deepen it; just "
                "notice it. When your mind wanders, and it will, notice that too and "
                "come back to the breath. That coming back is the practice.",
                "Five minutes is plenty to begin with. To finish, move your fingers "
                "and toes, roll onto your right side, rest there for a moment, and "
                "push yourself up slowly.")),

            ("Going further: yoga nidra", para(
                "If you like savasana, you may like "
                + a("yoga-nidra-nsdr-guide.html", "yoga nidra")
                + ", a longer guided rest done in the same position, which the "
                "internet now calls NSDR. Our guide explains what it is and how to "
                "try twenty minutes of it at home.",
                "If lying flat on your back is uncomfortable, because of your back or "
                "because you are later in pregnancy, lie on your side with a pillow "
                "between your knees. Rest is the point, not the shape.")),

            ("Practising with us", join_us(
                para, bullets,
                "Savasana is easier to learn in a room where everyone else is lying "
                "still too. Students come to SSM Nagar from Perungalathur, "
                "Tambaram, Selaiyur and further along the GST Road, and every one of "
                "the four batches closes this way.")),
        ],
        "related": ("yoga-nidra-nsdr-guide.html",
                    "Yoga nidra (NSDR): what it is, how to do it",
                    "Twenty minutes on the floor, awake but completely at rest."),
    }

    return [legs, chair, sav]
