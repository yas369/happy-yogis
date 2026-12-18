"""The Park 63 small-group post, written 17 December 2026 at yas's request
("a closed community minimal group classes session").

Built from the three Park 63 photos (ima44-46) and facts already on the site:
the room at Tower 20, the one 5:30-6:30 am batch, Surekha and her number, the
shape of the hour, the 2-day trial and the monthly packs yas set on
17 December. On purpose, nothing else: no group size, because none was given;
no claim that the complex is gated; no names of the people in the photos.
yas confirmed the same day that Park 63 is for Park 63 residents only and that
online classes are open to everyone, so the post now says so.
"""

LINK = 'class="text-blue font-medium hover:underline"'
SLUG = "small-group-yoga-classes-park-63-perungalathur.html"
RS = "&#8377;"


def a(href, text):
    return f'<a href="{href}" {LINK}>{text}</a>'


def make(para, bullets, photo):
    return {
        "slug": SLUG,
        "date": "2026-12-17",
        "date_text": "17 December 2026",
        "title": "Small-group yoga at Park 63, Perungalathur",
        "meta": ("Small-group yoga for the Park 63 community, New Perungalathur, Chennai: "
                 "a quiet room, neighbours on the mats, 5:30-6:30 am weekdays, with Surekha."),
        "standfirst": ("The Park\u00a063 batch is a class for the community that lives "
                       "there: one quiet room inside the complex, a small group of "
                       "neighbours on the mats, and a teacher with time for each of them."),
        "photo": "ima46",
        "short": [
            "One batch inside the Park 63 complex, for Park 63 residents only: 5:30 to 6:30 am, Monday to Friday.",
            "The group is kept small, so the teacher can watch and adjust each person.",
            f"Monthly packs: {RS}1,799 per person, {RS}3,449 for two from the same home, or {RS}5,099 for three.",
        ],
        "body": [
            ("A class inside the community", para(
                "The yoga room is in Tower&nbsp;20, inside Park&nbsp;63 in New "
                "Perungalathur. The people on the mats are neighbours. They come down "
                "from their own towers at 5:30 in the morning, and nobody has to find an "
                "autorickshaw or sit in GST Road traffic to get there.",
                "It is a community class in the plainest sense: a small group from the "
                "same complex, practising together every weekday morning with Surekha. "
                "A familiar face on the next mat makes an early start much easier to "
                "keep.")),

            ("Why a small group", para(
                "A big class has a back row. A small group does not. Surekha can see "
                "every mat, notice when someone's knees are taking the strain in a pose, "
                "and change it for them there and then, instead of calling one "
                "correction across a hall.",
                "It changes how the hour feels, too. A small room is quieter, nobody is "
                "performing for anyone, and a beginner does not disappear into a crowd. "
                "Most people who join have never done yoga before, and a small group is "
                "a gentle place to start.")),

            ("What the hour holds",
             para("It is the same practice taught at SSM Nagar: a warm-up, then asanas, "
                  "then pranayama, then a few minutes lying still. The photos here are "
                  "from those mornings.",
                  "The wall gets used a lot. A chair pose with your back against it, or "
                  "lying with your legs up it, lets a stiff body settle into a shape "
                  "without forcing it, which is what most bodies need at 5:30 in the "
                  "morning. The hour closes in savasana, lying flat and still, and in a "
                  "small room that quiet is easy to find.",
                  "If you are working around a knee, a back or a health condition, tell "
                  "Surekha before the class and the practice is adapted for you.")
             + photo("ima45", "Legs up the wall, mats side by side.")
             + photo("ima44", "Savasana to close the hour.")),

            ("Who it suits", bullets(
                "<strong>People who live in Park&nbsp;63.</strong> The batch is for "
                "residents only. The room is a short "
                "walk from home, and the class is over before the working day begins.",
                "<strong>Beginners.</strong> Nobody is pushed into a pose they are not "
                "ready for, and in a small group the teacher can show you each one.",
                "<strong>Anyone who would rather practise in a quiet room</strong> than "
                "in a busy class.",
                "<strong>Two people from the same home.</strong> There is a pack for two "
                "people who live together.")
             + para("If you live elsewhere, SSM Nagar is open to everyone and runs four "
                    "batches a day, and every batch is also available online. "
                    + a("yoga-new-perungalathur-ssm-nagar-or-park-63.html",
                        "SSM Nagar or Park 63?")
                    + " compares the two.")),

            ("Fees and how to start",
             para(f"Packs are monthly, five classes a week, Monday to Friday: {RS}1,799 "
                  f"per person, {RS}3,449 in total for two people from the same home, "
                  f"or {RS}5,099 for three. "
                  "You can see the packs and send an enquiry from "
                  + a("/#packs", "the packs section of our home page") + ".",
                  "Before you decide anything there is a 2-day trial: come for two "
                  "mornings, do the class, and decide afterwards. To book it, call or "
                  "message Surekha on 90256&nbsp;29706.")
             + bullets("<strong>Where</strong> &mdash; yoga room, Tower&nbsp;20, "
                       "Park&nbsp;63, New Perungalathur",
                       "<strong>When</strong> &mdash; 5:30 to 6:30 am, Monday to Friday",
                       "<strong>Who</strong> &mdash; Surekha, on +91 90256 29706")),
        ],
        "related": ("new-yoga-centre-park-63-perungalathur.html",
                    "A second centre: the yoga room at Park 63",
                    "What opened at Tower 20 in October, who teaches it and how to start."),
    }
