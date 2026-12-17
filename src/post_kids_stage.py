"""Two posts built around the photos of our children performing on stage,
written 16 December 2026 at yas's request.

yas asked for the posts to say nothing about where the competition was held
"or anything", and to focus on Happy Yogis and its students. So, on purpose:
no venue, city, date, organiser or event name, no child's name, no results,
medals or rankings, and no quotes. The photos had the other organisation's
banner, certificates and trophy plaques blurred before they were made.

The posts keep to what the site already says about children's classes
(they practise with their parents, nobody is ranked in class, deep poses are
taught slowly, 2-day trial) and to what the photos show.
"""

LINK = 'class="text-blue font-medium hover:underline"'


def a(href, text):
    return f'<a href="{href}" {LINK}>{text}</a>'


def make(para, bullets, photo):
    on_stage = {
        "slug": "kids-yoga-students-on-stage.html",
        "date": "2026-12-16",
        "date_text": "16 December 2026",
        "title": "Our young yogis on stage",
        "meta": ("Photos of Happy Yogis children performing yoga on stage, and what a day "
                 "like that teaches a child about practice, patience and confidence."),
        "standfirst": ("A group of our children recently took their practice out of the "
                       "hall and onto a stage. These are their photos, and what we think a "
                       "day like that gives a child."),
        "photo": "ima48",
        "short": [
            "A group of our students took part in a yoga competition and performed on stage.",
            "We are not writing about results. We are writing about how they carried themselves.",
            "Competing is a choice families make. Nobody is ranked in our classes.",
        ],
        "body": [
            ("A day out of the hall", para(
                "Most of the year our children practise in the hall in SSM Nagar, on the mat "
                "next to a parent, in the same batches as everyone else. This time a group of "
                "them took part in a yoga competition and carried that practice onto a stage, "
                "in their Happy Yogis t-shirts.",
                "We are not going to write about results here. What we wanted to share is "
                "what we saw in the photos: children who were calm, focused and clearly "
                "enjoying themselves.")
             + photo("ima48", "Our students together on the day.")),

            ("Waiting your turn is part of it",
             para("A stage teaches something a class rarely does: how to wait. Most of the "
                  "day is spent sitting at the edge, watching other children, and staying "
                  "ready for your own turn.",
                  "That is harder for a child than any pose. Watching quietly, staying warm, "
                  "cheering for a friend and then stepping up when it is your moment is a "
                  "small lesson in patience, and our students handled it well.")
             + photo("ima52", "One student holds her pose while the others wait their turn "
                              "at the edge of the stage.")),

            ("Holding a pose when people are watching",
             para("At home a balance can wobble and nobody minds. On a stage, with people "
                  "watching, the same balance asks for a still gaze, slow breathing and a "
                  "quiet mind. Those are exactly the things the class works on with children: "
                  "balance and concentration, not just flexibility.")
             + photo("ima53", "Two students, two very different poses, held at the same "
                              "moment.")
             + photo("ima54", "A kneeling balance on one mat and a deep forward fold on the "
                              "next.")),

            ("What a day like this gives a child", bullets(
                "<strong>Confidence.</strong> Standing up in front of people you do not know "
                "and doing something you practised is a feeling children remember.",
                "<strong>A reason to practise regularly.</strong> Preparing for a day like "
                "this turns practice into a habit, and the habit is what lasts.",
                "<strong>Being fine with a wobble.</strong> Not every pose goes perfectly. "
                "Learning to steady yourself and carry on is worth more than the pose.",
                "<strong>Being part of a team.</strong> They waited together and cheered for "
                "each other, and that matters as much as their own turn.")),

            ("Competing is a choice, not a requirement", para(
                "In our classes nobody is ranked, and no child is held up as the example. "
                "That does not change. Taking part in a competition is something a family "
                "chooses, and a child who would rather keep practising in the hall is just "
                "as much a Happy Yogi.",
                "If you are thinking about yoga for your own child, "
                + a("yoga-classes-for-children-perungalathur.html",
                    "yoga classes for children in New Perungalathur")
                + " explains how the batches work, and the "
                + a("kids-yoga-parent-guide.html", "parent's guide to kids yoga")
                + " answers the questions parents ask most. There is a 2-day trial, so your "
                "child can try a batch before you decide anything.")),
        ],
        "related": ("children-yoga-poses-our-students-hold.html",
                    "The yoga poses our children showed on stage",
                    "The shapes in these photos, and what goes into each of them."),
    }

    poses = {
        "slug": "children-yoga-poses-our-students-hold.html",
        "date": "2026-12-16",
        "date_text": "16 December 2026",
        "title": "The yoga poses our children showed on stage",
        "meta": ("The yoga poses Happy Yogis children showed on stage: standing balances, arm "
                 "balances and backbends, and what goes into each of them."),
        "standfirst": ("Photos from the day our students performed on stage, and what goes "
                       "into each of the shapes in them. Mostly a lot of patient practice."),
        "photo": "ima56",
        "short": [
            "Standing balances, arm balances and deep backbends, all held by our students.",
            "Shapes like these take a long time to build. None of them is a starting point.",
            "Please do not copy them from a photo. A teacher builds them up step by step.",
        ],
        "body": [
            ("Before you look at the photos", para(
                "These pictures are from the day a group of our children performed on stage. "
                "They are proud of them, and so are we. But please treat them as the end of a "
                "long road, not a place to start.",
                "Children bend easily, which makes it easy to push them too far. Every shape "
                "below was built up slowly, with a teacher watching. If your child wants "
                "something to try at home, "
                + a("children-yoga-poses-at-home.html", "six easy poses at home")
                + " is the right place to begin.")),

            ("Standing balances",
             para("Balance is where children's yoga usually begins, and where it stays "
                  "interesting for years. A one-legged pose looks simple until someone is "
                  "watching. What holds it up is a steady standing leg, eyes fixed on one "
                  "point and slow breathing.")
             + photo("ima49", "Balancing on one leg while holding the other foot behind the "
                              "head. This one takes a long time to build.")
             + photo("ima50", "A calm seated pose on one mat and a one-legged balance on the "
                              "next.")
             + photo("ima51", "Standing tall on one leg, arms lifted, eyes forward.")),

            ("Arm balances",
             para("Arm balances are the poses children ask for, because they look difficult "
                  "and feel like an achievement. They are also where a teacher has to be "
                  "firm about wrists and shoulders, and about not trying it before the body "
                  "is ready.")
             + photo("ima53", "Lifting crossed legs off the mat on the hands. Strong wrists "
                              "and a lot of patience.")
             + photo("ima55", "A crouched balance with the ankles crossed and the fingertips "
                              "on the mat.")),

            ("Backbends and folds",
             para("Deep backbends and folds come last. They need a spine that has been "
                  "opened gradually and legs strong enough to hold the body up while it "
                  "bends. None of the students you see here got there quickly.")
             + photo("ima56", "A deep standing backbend, held with a smile.")
             + photo("ima54", "A forward fold with the head resting on the mat, next to a "
                              "kneeling balance.")
             + photo("ima52", "Lying back and holding both feet overhead.")),

            ("What a parent should take from this", bullets(
                "<strong>Week one looks nothing like this.</strong> Most children start with "
                "standing poses, simple backbends and forward folds.",
                "<strong>Nobody is pushed.</strong> The practice is adjusted to each child, "
                "the same as it is for every adult in the room.",
                "<strong>Tell us about health first.</strong> If your child has a health "
                "condition or an old injury, tell the teacher before the first class.",
                "<strong>Try before you decide.</strong> There is a 2-day trial, so your "
                "child can sit in on a batch and see how they take to it.")
             + para("To see how the batches work for children, read "
                    + a("yoga-classes-for-children-perungalathur.html",
                        "yoga classes for children in New Perungalathur")
                    + ", or "
                    + a("why-yoga-is-good-for-children.html", "why yoga is good for children")
                    + " if you are still deciding.")),
        ],
        "related": ("kids-yoga-students-on-stage.html",
                    "Our young yogis on stage",
                    "The day our children took their practice onto a stage, and what it "
                    "gave them."),
    }

    return [on_stage, poses]
