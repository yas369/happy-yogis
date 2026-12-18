"""Eight posts written 18 December 2026 at yas's request: four on women's
batches and privacy, four for readers in Tambaram, Perungalathur and Selaiyur.

Rules kept on purpose:
- Every post names the 10:00 to 11:00 am women-only batch at SSM Nagar
  (yas, 18 Dec 2026: "Mention women batches in new blogs").
- Only site facts: content.BATCHES, the 2-day trial (price unpublished), the
  monthly packs in plans.PRICES, online at all four times with the same
  teachers, Karthika teaching every SSM Nagar batch, the privacy policy's own
  words on enquiries, disappearing messages and photo removal.
- Nothing is said about how teachers correct (by hand or by word), about who
  else is in the building, or about cameras on the online class beyond "it is
  live and the teacher can see you": none of that is on the site.
- Readers are sent to SSM Nagar (open to everyone) or online, never to Park 63.
- The local posts aim at intents the area pages do not cover (Selaiyur by
  name, college students in Tambaram, seniors in Perungalathur, families), and
  link to those pages for directions instead of repeating them. No travel
  times or distances.
- Each post ends with a few questions, which also go into FAQPage markup
  (blog.post_schema reads p["faq"]).
"""
from plans import PRICES

LINK = 'class="text-blue font-medium hover:underline"'
RS = "&#8377;"
DATE, DATE_TEXT = "2026-12-18", "18 December 2026"


def a(href, text):
    return f'<a href="{href}" {LINK}>{text}</a>'


LADIES = "the 10:00 to 11:00 am women-only batch"
PLANS = a("/#packs", "the packs section")
TAMB = a("yoga-classes-tambaram.html", "Yoga classes near Tambaram")
PERU = a("yoga-classes-perungalathur.html", "yoga classes in Perungalathur")
WOMEN = a("yoga-classes-near-me-for-women-chennai.html", "yoga classes for women")


def batches(bullets):
    return bullets(
        "<strong>5:30 am</strong> &mdash; 45 minutes, done before the day starts",
        "<strong>6:15 am</strong> &mdash; our busiest hour, mixed ages and abilities",
        "<strong>10:00 am</strong> &mdash; women only, taught by a woman teacher, Karthika",
        "<strong>5:00 pm</strong> &mdash; the evening batch")


def price_line():
    return (f"Packs are monthly, five classes a week: {RS}{PRICES['g1']} per person, "
            f"{RS}{PRICES['g2']} for two from the same home, or {RS}{PRICES['g3']} for three. "
            f"The price is the same online or at the centre. See {PLANS}. Before you "
            "decide, there is a 2-day trial: message us on WhatsApp and we will book you "
            "into a batch.")


def make(para, bullets, photo, qa):
    def faq_section(pairs):
        return ("Questions people ask", qa(pairs))

    # ------------------------------------------------------------ women 1
    w1_faq = [
        ("Is the 10 am batch only for women?",
         "Yes. The 10:00 to 11:00 am batch at SSM Nagar, Monday to Friday, is for "
         "women only. The other three batches are open to everyone."),
        ("Can I join the women-only batch online?",
         "Yes. Every batch, the women-only batch included, is also taught live online, "
         "and you can move between online and SSM Nagar as your week allows."),
        ("I have never done yoga. Can I still join?",
         "Yes. Most people who join have never done yoga before, and the practice is "
         "adjusted person by person."),
    ]
    w1 = {
        "slug": "women-only-yoga-classes-10am-batch.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Women-only yoga classes: the 10 am batch",
        "meta": "Women-only yoga classes, 10 to 11 am, Monday to Friday, at SSM Nagar, New Perungalathur, or online, with a woman teacher. Near Tambaram, Selaiyur.",
        "standfirst": ("The tiffin is packed, the school van has gone, and the house is "
                       "quiet for a while. That is the hour our women-only batch was "
                       "made for: women students, taught by a woman teacher."),
        "photo": "ima10",
        "short": [
            "The 10:00 to 11:00 am batch at SSM Nagar is for women only, Monday to Friday.",
            "A woman teacher, Karthika, teaches it. You can join in person or online.",
            "Packs start at " + RS + PRICES["g1"] + " a month, with a 2-day trial first.",
        ],
        "body": [
            ("Why 10 in the morning", para(
                "Most yoga batches run at dawn or in the evening, which are exactly the "
                "hours a home needs you most: breakfast, lunch boxes, the school run, "
                "dinner, homework. By ten, the first rush is usually over and the next "
                "one has not started.",
                "That is why the 10:00 am batch at our SSM Nagar centre is the one "
                "homemakers choose, along with women who work shifts and have their "
                "mornings free. It runs Monday to Friday and it is for women only.")),

            ("What the hour looks like", para(
                "It is the same practice as every other batch: a warm-up, asanas, "
                "pranayama (breathing practice) and a few minutes of lying still at the "
                "end. Karthika, who has practised and taught yoga for more than ten "
                "years, takes every batch at SSM Nagar, this one included.",
                "Nobody needs to be flexible on the first day. Most people who join us "
                "have never done yoga before, and the practice is adjusted for each "
                "person. If you have PCOD, a thyroid condition, knee trouble, or you "
                "are pregnant or recently delivered, tell the teacher before you start, "
                "and check with your doctor too.")),

            ("If leaving the house is the hard part", para(
                "Some days you cannot step out: a child is home sick, someone is coming "
                "to fix the fridge. The women-only batch is also taught live online at the "
                "same time, so you can join from home on those days and come to SSM "
                "Nagar on the others. The price does not change.")),

            ("Practicalities", para(
                "Wear something you can move in. Every student is given a Happy Yogis "
                "T-shirt, and once you join you can leave your mat at the centre rather "
                "than carrying it each day. SSM Nagar is near Perungalathur railway "
                "station, one stop from Tambaram, and many of our students come from "
                "Tambaram and Selaiyur. " + TAMB + " has the directions.")
             + para(price_line())),

            faq_section(w1_faq),
        ],
        "faq": w1_faq,
        "related": ("yoga-for-women-over-40.html",
                    "Yoga for women over 40: how to start gently",
                    "Where to begin when your body is not the one you had at 25."),
    }

    # ------------------------------------------------------------ women 2
    w2_faq = [
        ("Who teaches the women-only batch?",
         "Karthika. She teaches every batch at the SSM Nagar centre, including the "
         "10:00 to 11:00 am batch for women."),
        ("Is the teacher the same every day?",
         "At SSM Nagar, yes: Karthika takes all four batches, Monday to Friday."),
        ("Can I ask questions before I join?",
         "Yes. Message us on WhatsApp or call, and book the 2-day trial so you can see "
         "the class for yourself before you pay for a month."),
    ]
    w2 = {
        "slug": "woman-yoga-teacher-women-only-batch.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "A woman yoga teacher for a women-only batch",
        "meta": "Want a women-only yoga batch with a woman teacher? Questions to ask any centre, and our answer: Karthika's 10 am women-only batch at SSM Nagar.",
        "standfirst": ("Plenty of women would simply rather learn from a woman teacher, in a "
                       "women-only batch. That is a reasonable thing to want, and a few "
                       "plain questions will tell you whether a class offers it."),
        "photo": "ima47",
        "short": [
            "Ask who teaches the batch you would join, and whether it is the same person every day.",
            "Ask whether the batch is for women only, and at what time.",
            "At SSM Nagar, Karthika teaches every batch, including the 10 to 11 am batch for women only.",
        ],
        "body": [
            ("Why it matters to many women", para(
                "Yoga asks you to move in front of someone, to be watched closely while "
                "you hold a pose, and often to talk about your body: a sore back, your "
                "periods, PCOD, a pregnancy. Many women find all of that easier with a "
                "woman teacher and other women around them. You do not have to justify "
                "it to anyone.")),

            ("Questions to ask any centre", bullets(
                "<strong>Who teaches the batch I would join?</strong> A centre with one "
                "name on its website may still send a different teacher to the time "
                "that suits you.",
                "<strong>Is it the same teacher every day?</strong> A teacher who sees "
                "you daily learns how your body moves and what to change.",
                "<strong>Is any batch for women only?</strong> If so, at what time, and "
                "is it in person, online or both?",
                "<strong>How will I be corrected?</strong> Some teachers adjust a pose "
                "by hand, some only by words. It is fair to ask, and fair to say which "
                "you prefer.",
                "<strong>Who reads my messages?</strong> If you will be writing about "
                "a health condition, it helps to know who sees it.",
                "<strong>Can I try before paying?</strong> A trial tells you more than "
                "any answer on the phone.")),

            ("Our answer", para(
                "At our SSM Nagar centre in New Perungalathur, every batch is taught "
                "by Karthika, who has practised and taught yoga for more than ten years. "
                "The 10:00 to 11:00 am batch, Monday to Friday, is for women only. The "
                "other three batches are open to everyone.",
                "The online classes run at all four times, taught by the same teachers, "
                "so the women-only batch can be joined from home too. For the questions about "
                "messages and health details, our post on "
                + a("women-only-yoga-pcod-tell-your-teacher.html",
                    "telling your teacher about your health, privately")
                + " goes through what we keep and what we do not.")),

            ("Trying it", batches(bullets)
             + para("Students come to SSM Nagar from Perungalathur, Tambaram, Selaiyur "
                    "and further along the GST Road. " + price_line())),

            faq_section(w2_faq),
        ],
        "faq": w2_faq,
        "related": ("how-to-choose-a-yoga-instructor.html",
                    "How to choose a yoga instructor near you",
                    "Training, experience and the questions that tell you most."),
    }

    # ------------------------------------------------------------ women 3
    w3_faq = [
        ("Can I join the women-only batch online?",
         "Yes. The 10:00 to 11:00 am women-only batch is taught live online as well as at "
         "SSM Nagar, Monday to Friday."),
        ("Does the teacher see me in an online class?",
         "Yes. The online classes are live, so the teacher can see your posture and "
         "tell you what to change. That is the point of a live class over a recording."),
        ("What if I am not comfortable on camera?",
         "Tell us before you join and ask how the batch works. You can also come to SSM "
         "Nagar in person instead, on the same pack."),
    ]
    w3 = {
        "slug": "women-only-online-yoga-at-home.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Women-only online yoga at home, kept private",
        "meta": "Women-only online yoga from home, live with a woman teacher at 10 am: how to set up so the camera shows your mat, not your house.",
        "standfirst": ("In our women-only online batch, the people who see you are other "
                       "women and a woman teacher. Set up well, "
                       "they see your mat and your posture, and very little of your home "
                       "or your family."),
        "photo": "ima3",
        "short": [
            "Our online classes are live, so the teacher can watch your posture and correct it.",
            "Point the camera at your mat, not the room, and use earphones.",
            "The 10:00 to 11:00 am women-only batch is taught online too, by a woman teacher.",
        ],
        "body": [
            ("Why the camera matters", para(
                "A recorded video cannot tell you that your knee is drifting past your "
                "toes. A teacher watching you live can, which is why we teach online "
                "classes live and not as recordings. Online classes run at all four batch "
                "times, in Tamil and English, taught by the same teachers as the room.",
                "So the question is not whether you are seen, but what is seen. A few "
                "minutes of setting up once makes a big difference.")),

            ("Setting up your space", bullets(
                "<strong>Choose the spot first.</strong> A strip of floor as long as "
                "you are, with a plain wall or a closed door behind it.",
                "<strong>Aim the camera at the mat.</strong> Prop the phone or laptop "
                "low, a few steps away, so your whole body fits from head to feet. That "
                "framing shows the teacher what they need and little else.",
                "<strong>Check the background once.</strong> Look at the screen before "
                "the class starts: photos on the wall, a mirror, an open bedroom door.",
                "<strong>Use earphones.</strong> The teacher's voice stays with you, "
                "and the rest of the house does not hear the class.",
                "<strong>Tell the household.</strong> A note on the door or a word at "
                "breakfast saves someone walking into frame.",
                "<strong>Wear what you would wear to class.</strong> Comfortable "
                "clothes you can move in, the same as at the centre.")),

            ("Why the women-only batch online", para(
                "If you would rather share the screen only with other women, join "
                + LADIES + ". It runs online at the same time as it runs at SSM Nagar, "
                "Monday to Friday, and Karthika teaches it. Many women choose it because "
                "it falls after the morning rush at home.",
                "If something about the online class makes you uneasy, say so before "
                "you join and ask how the batch works. Nothing stops you coming to SSM "
                "Nagar instead: online students can attend in person on the same pack.")),

            ("Joining", batches(bullets)
             + para(price_line() + " Our guide to "
                    + a("online-yoga-classes-near-me-how-to-choose.html",
                        "choosing an online yoga class")
                    + " has more on live versus recorded classes.")),

            faq_section(w3_faq),
        ],
        "faq": w3_faq,
        "related": ("online-or-in-person-yoga-how-to-decide.html",
                    "Online or in person yoga? How to decide",
                    "When the room helps, when home is better, and why most people mix."),
    }

    # ------------------------------------------------------------ women 4
    w4_faq = [
        ("Should I put my health condition in my first WhatsApp message?",
         "No need. Our privacy policy asks you not to include medical details in your "
         "first message. Ask the owner how to talk to the teacher privately instead."),
        ("Do WhatsApp enquiries stay in the chat?",
         "Disappearing messages are turned on for WhatsApp enquiries, so the timer in the "
         "chat decides when they go. Records needed to manage enrolment may be kept "
         "separately; you can ask the owner about any of them."),
        ("Can a photo of me be taken off the website?",
         "Yes. Ask the owner on WhatsApp, by phone or in person."),
    ]
    w4 = {
        "slug": "women-only-yoga-pcod-tell-your-teacher.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Women-only yoga and PCOD: tell your teacher",
        "meta": "In a women-only yoga class, what to tell your teacher about PCOD, thyroid, periods or pregnancy, how to say it privately, and what we keep.",
        "standfirst": ("A women-only class with a woman teacher makes this easier. "
                       "Your teacher needs to know a little about your health to adapt "
                       "the practice. Nobody else does. Here is how to share the first "
                       "without the second."),
        "photo": "ima5",
        "short": [
            "Tell the teacher before your first class; one or two sentences is enough.",
            "Leave medical details out of your first WhatsApp message and ask for a private word.",
            "Disappearing messages are on for our WhatsApp enquiries.",
        ],
        "body": [
            ("Why the teacher needs to know", para(
                "PCOD, a thyroid condition, a bad knee, a recent delivery, a pregnancy: "
                "each one changes what a good practice looks like for you. If the teacher "
                "knows before the first class, the practice is adjusted from day one. "
                "If they do not, you are left guessing which poses to skip.",
                "Yoga sits alongside medical care and does not replace it, so check with "
                "your doctor as well, especially if you are under treatment.")),

            ("What to say, and what you can keep", para(
                "You do not need to hand over reports. A teacher needs to know three "
                "things:")
             + bullets(
                "what the condition is, in a word or two;",
                "whether you are being treated for it, and anything your doctor has told "
                "you to avoid;",
                "anything that hurts or worries you in particular.")
             + para("The rest is yours. If something changes later, a new pregnancy or "
                    "an injury, tell the teacher again before the next class.")),

            ("How to say it privately", para(
                "Our privacy policy asks you to leave medical details out of your first "
                "WhatsApp enquiry. Book the trial first. Then, if you need the practice "
                "adapted, ask the owner how to talk it over privately with the teacher.",
                "If you would feel easier among women only, join " + LADIES + " at SSM "
                "Nagar, Monday to Friday. Karthika teaches it, in person and online.")),

            ("What we keep, and what we do not", bullets(
                "<strong>The website does not ask for health details.</strong> The class "
                "picker and packs only build a WhatsApp message with the centre, format "
                "and batch you chose.",
                "<strong>The chat helper keeps a phone number or email</strong>, only if "
                "you leave one so the centre can call you back. It goes into the centre's "
                "Google Sheet and the owner gets an email.",
                "<strong>Disappearing messages are on for WhatsApp enquiries.</strong> "
                "Records needed to manage enrolment may be kept separately.",
                "<strong>Photographs.</strong> You can ask for a photo of you to be taken "
                "off the website.")
             + para("You can ask the owner what we hold about you, or ask for it to be "
                    "corrected or deleted. The full details are in our "
                    + a("privacy-policy.html", "privacy policy") + ".")),

            ("Coming to a class", batches(bullets)
             + para("SSM Nagar is in New Perungalathur, near the railway station, and "
                    "students come in from Tambaram and Selaiyur too. " + price_line())),

            faq_section(w4_faq),
        ],
        "faq": w4_faq,
        "related": ("yoga-classes-near-me-for-women-chennai.html",
                    "Yoga classes near me for women in Chennai",
                    "A ladies-only morning batch, mixed batches at other times, and what to tell your teacher."),
    }

    # Children (yas, 18 Dec 2026): "The kids can join in any batch excluding
    # the women batch". There is no separate children's batch; children
    # practise in the same batches as adults. Park 63 in person stays
    # residents only, so these posts point to SSM Nagar or online.
    KIDS = a("yoga-classes-for-children-perungalathur.html", "yoga classes for children")
    KIDS_RULE = ("Children can join any batch except the 10:00 am one, which is for "
                 "women only. There is no separate children's batch: they practise in "
                 "the same class as the adults, often next to a parent.")

    # ------------------------------------------------------------ local 1: Tambaram
    l1_faq = [
        ("Can children from Tambaram join?",
         "Yes. Children can join any batch except the 10:00 to 11:00 am batch, which is "
         "for women only. There is no separate children's batch."),
        ("Is there a women-only batch near Tambaram?",
         "Yes. The 10:00 to 11:00 am batch at SSM Nagar, one train stop from Tambaram, is "
         "for women only, Monday to Friday, taught by a woman teacher, Karthika."),
        ("Can a mother and child come together?",
         "Yes, in the 5:30 am, 6:15 am or 5:00 pm batch. The 10:00 am batch is for women "
         "only, so children do not come to that one."),
    ]
    l1 = {
        "slug": "yoga-near-tambaram-women-children.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga near Tambaram for women and children",
        "meta": ("Yoga near Tambaram for women and children: a women-only 10 am batch, "
                 "children welcome in every other batch, one train stop away at SSM Nagar."),
        "standfirst": ("Many Tambaram families split the day the same way: the children "
                       "at school in the morning, everyone home in the evening. Our "
                       "batches fit around both."),
        "photo": "ima1",
        "short": [
            "Women: the 10:00 to 11:00 am batch at SSM Nagar is women only, taught by a woman teacher.",
            "Children can join any other batch: 5:30 am, 6:15 am or 5:00 pm.",
            "SSM Nagar is one train stop from Tambaram, near Perungalathur station.",
        ],
        "body": [
            ("Fitting yoga around the school day", para(
                "Our SSM Nagar centre in New Perungalathur is one stop from Tambaram on "
                "the Chengalpattu line, close to Perungalathur station, or a short way "
                "down the GST Road. Many of our students come from Tambaram, and a lot "
                "of them are mothers working out how yoga fits around school.",
                "The answer most of them land on has two parts: a women-only hour for "
                "themselves in the morning, and a batch the children can share with "
                "them in the evening or before school.")),

            ("For women: the 10 am women-only batch", para(
                LADIES[0].upper() + LADIES[1:] + " runs Monday to Friday, after the school "
                "run. Only women attend, and a woman teacher, Karthika, teaches it. "
                "It is also taught live online at the same time, for the days you "
                "cannot make the trip.")),

            ("For children: any other batch", para(
                KIDS_RULE,
                "The 6:15 am batch has the widest mix, from school children to retired "
                "members. The 5:00 pm batch fits after school and has a lot of school "
                "and college students. For children the focus is balance, concentration "
                "and enjoying it, not flexibility. " + KIDS + " explains what the hour "
                "looks like for them.")),

            ("Getting here and joining", batches(bullets)
             + para(TAMB + " has the directions. " + price_line())),

            faq_section(l1_faq),
        ],
        "faq": l1_faq,
        "related": ("yoga-classes-tambaram.html",
                    "Yoga classes near Tambaram",
                    "Getting to SSM Nagar from Tambaram and Selaiyur."),
    }

    # ------------------------------------------------------------ local 2: Perungalathur
    l2_faq = [
        ("Is there a children's yoga batch in Perungalathur?",
         "There is no separate children's batch. Children join the adult batches, any "
         "except the 10:00 to 11:00 am batch, which is for women only."),
        ("Is there a women-only yoga class in Perungalathur?",
         "Yes. The 10:00 to 11:00 am batch at SSM Nagar, New Perungalathur, Monday to "
         "Friday, is for women only and taught by a woman teacher, Karthika."),
        ("Can I join the Park 63 batch?",
         "The Park 63 batch in person is for Park 63 residents only. Everyone else is "
         "welcome at SSM Nagar or online."),
    ]
    l2 = {
        "slug": "yoga-perungalathur-women-children.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga in Perungalathur for women and children",
        "meta": ("Yoga in Perungalathur for women and children: a women-only 10 am batch "
                 "with a woman teacher, and children welcome in every other batch at SSM Nagar."),
        "standfirst": ("If you live in Perungalathur, the centre is close enough that the "
                       "hard part is not the journey. It is choosing the hour that suits "
                       "you, and the one that suits the children."),
        "photo": "ima10",
        "short": [
            "The 10:00 to 11:00 am batch at SSM Nagar is women only, with a woman teacher.",
            "Children can join any other batch; there is no separate children's batch.",
            "SSM Nagar is open to everyone; Park 63 in person is for its residents only.",
        ],
        "body": [
            ("Two hours that matter to most families", para(
                "Our SSM Nagar centre in New Perungalathur runs four batches, Monday to "
                "Friday, and is open to everyone. For most Perungalathur families two of "
                "those questions come up first: is there a class only for women, and can "
                "the children come? Yes to both, at different times.")),

            ("Women only, 10 to 11 am", para(
                "The 10:00 am batch is for women only, and a woman teacher, Karthika, "
                "teaches it. Homemakers come to it after the morning rush, and so do women "
                "who work shifts. If you would rather start at dawn, the 5:30 and 6:15 am "
                "batches are open to women too, alongside everyone else.",
                "Our post on " + a("women-only-yoga-classes-10am-batch.html",
                                    "women-only yoga classes") + " has more on that hour.")),

            ("Children, in every other batch", para(
                KIDS_RULE,
                "A child next to a parent copies the parent, and both of you practising "
                "is what lasts. Nobody is pushed into a pose and nobody is ranked. Our "
                "students have also performed at competitions and on stage, which some "
                "children find a good reason to keep going. " + KIDS + " covers the "
                "rest.")),

            ("Which centre", para(
                "Park 63 has its own 5:30 am batch, for Park 63 residents only. Everyone "
                "else, children included, is welcome at SSM Nagar or in the online "
                "batches. " + PERU + " shows where both centres are.")
             + batches(bullets) + para(price_line())),

            faq_section(l2_faq),
        ],
        "faq": l2_faq,
        "related": ("yoga-classes-for-children-perungalathur.html",
                    "Yoga classes for children in New Perungalathur",
                    "Children practise with the grown-ups, not away from them."),
    }

    # ------------------------------------------------------------ local 3: Selaiyur
    l3_faq = [
        ("Is there a Happy Yogis centre in Selaiyur?",
         "No. Our centres are in New Perungalathur. Selaiyur students come to SSM Nagar or "
         "join the same batches online."),
        ("Can women in Selaiyur join the women-only batch from home?",
         "Yes. The 10:00 to 11:00 am women-only batch is also taught live online, Monday to "
         "Friday, by a woman teacher, Karthika."),
        ("Can my child join from Selaiyur?",
         "Yes. Children can join any batch except the 10:00 am women-only batch."),
    ]
    l3 = {
        "slug": "yoga-selaiyur-women-children.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Selaiyur yoga for women and children",
        "meta": ("Yoga for women and children in Selaiyur: a women-only 10 am batch, online "
                 "or at SSM Nagar, and children welcome in every other batch. 2-day trial."),
        "standfirst": ("We do not have a centre in Selaiyur, and we would rather say so "
                       "up front. What we do have is a women-only batch you can join from "
                       "home, and batches the children can join too."),
        "photo": "ima4",
        "short": [
            "Our nearest centre to Selaiyur is SSM Nagar in New Perungalathur; every batch is also live online.",
            "Women can join the 10 to 11 am women-only batch from home.",
            "Children can join any batch except that one.",
        ],
        "body": [
            ("Two ways to practise from Selaiyur", para(
                "Selaiyur students practise with us in one of two ways: at the SSM Nagar "
                "centre in New Perungalathur, or online from home, taught live by the "
                "same teacher. Many mix the two, and the pack is the same price either way.")),

            ("Women: the women-only batch, without the trip", para(
                LADIES[0].upper() + LADIES[1:] + " is taught at SSM Nagar and live online "
                "at the same time, Monday to Friday, by a woman teacher, Karthika. A "
                "woman in Selaiyur can join it from home on busy days and come in on the "
                "others. Our post on " + a("women-only-online-yoga-at-home.html",
                                           "women-only online yoga at home")
                + " covers setting up so the camera shows your mat, not your house.")),

            ("Children: any other batch", para(
                KIDS_RULE,
                "For children the 5:00 pm batch usually fits best after school; the 6:15 am "
                "batch suits a family that likes to start early together.")),

            ("Coming in to SSM Nagar", para(
                "SSM Nagar is in New Perungalathur, near Perungalathur railway station, "
                "one stop from Tambaram on the Chengalpattu line, just off the GST Road. "
                "Ask us on WhatsApp for the easiest way from your street. "
                + TAMB + " has more on getting here.")
             + batches(bullets) + para(price_line())),

            faq_section(l3_faq),
        ],
        "faq": l3_faq,
        "related": ("online-or-in-person-yoga-how-to-decide.html",
                    "Online or in person yoga? How to decide",
                    "When the room helps, when home is better, and why most people mix."),
    }

    # ------------------------------------------------------------ local 4: mothers and children
    l4_faq = [
        ("How much is it for a mother and child?",
         "Two people from the same home pay " + RS + PRICES["g2"] + " a month in total, and "
         "three pay " + RS + PRICES["g3"] + ". Each pack is five classes a week."),
        ("Can a child come to the women-only batch with their mother?",
         "No. The 10:00 to 11:00 am batch is for women only. Children can join any other "
         "batch."),
        ("Can people on one family pack come to different batches?",
         "Yes. Each person on a family pack can come to any batch, except that the "
         "10:00 to 11:00 am batch is for women only."),
        ("Do you come from Tambaram, Perungalathur and Selaiyur?",
         "Yes. Families come to SSM Nagar in New Perungalathur from all three, and every "
         "batch is also taught live online."),
    ]
    l4 = {
        "slug": "mother-and-child-yoga-family-packs.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga for mothers and children: family packs",
        "meta": ("Mother and child yoga near Tambaram, Perungalathur and Selaiyur: packs for "
                 "two or three from one home, a women-only 10 am batch, children in the rest."),
        "standfirst": ("It is easier to keep going when someone at home is going too. "
                       "Our packs for two or three people from the same home make that "
                       "cheaper, and our timetable makes room for mothers on their own too."),
        "photo": "ima22",
        "short": [
            "Two from one home pay " + RS + PRICES["g2"] + " a month in total; three pay " + RS + PRICES["g3"] + ".",
            "Children can join any batch except the 10 to 11 am women-only batch.",
            "Mothers can practise with their children, or take the women-only hour for themselves.",
        ],
        "body": [
            ("Why practise together", para(
                "Most people who stop yoga stop because the habit slips, not because they "
                "stop liking it. A mother and child, two sisters, or a whole family going "
                "together usually get each other out of the door on the mornings it is "
                "hard. A child on the next mat copies what you do.")),

            ("The packs for one home", bullets(
                f"<strong>Two people</strong> &mdash; {RS}{PRICES['g2']} a month in total, "
                f"which saves {RS}{PRICES['save2']} against two single packs.",
                f"<strong>Three people</strong> &mdash; {RS}{PRICES['g3']} a month in total, "
                f"which saves {RS}{PRICES['save3']}.",
                "Every group pack is five classes a week, Monday to Friday, and the price "
                "is the same online or at the centre.")
             + para("See " + PLANS + " for the details, and start with a 2-day trial.")),

            ("Which batch for whom", para(
                KIDS_RULE,
                "So a mother and child can practise side by side at 5:30 am, 6:15 am or "
                "5:00 pm. A mother who wants an hour of her own can take "
                + LADIES + ", Monday to Friday, taught by a woman teacher, Karthika, in "
                "person or online. On a family pack, each of you can pick any batch, so "
                "two of you can come at different times. The one limit is the 10 am "
                "batch, which is for women only.")),

            ("From Tambaram, Perungalathur or Selaiyur", para(
                "SSM Nagar is in New Perungalathur, near the railway station, one stop past "
                "Tambaram, so families from Tambaram and Selaiyur can come down the GST "
                "Road or by train. " + TAMB + " and " + PERU + " have the directions. On "
                "days when getting everyone out is impossible, every batch is also taught "
                "live online.")
             + batches(bullets)),

            faq_section(l4_faq),
        ],
        "faq": l4_faq,
        "related": ("kids-yoga-parent-guide.html",
                    "Kids yoga: a parent's safe-start guide",
                    "What to check before your child starts."),
    }

    return [w1, w2, w3, w4, l1, l2, l3, l4]
