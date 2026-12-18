"""Eight posts written 18 December 2026 at yas's request: four on women's
batches and privacy, four for readers in Tambaram, Perungalathur and Selaiyur.

Rules kept on purpose:
- Every post names the 10:00 to 11:00 am ladies-only batch at SSM Nagar
  (yas, 18 Dec 2026: "Mention women batches in new blogs").
- Only site facts: content.BATCHES, the 2-day trial (price unpublished), the
  monthly plans in plans.PRICES, online at all four times with the same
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


LADIES = "the 10:00 to 11:00 am ladies-only batch"
PLANS = a("/#plans", "the plans section")
TAMB = a("yoga-classes-tambaram.html", "Yoga classes near Tambaram")
PERU = a("yoga-classes-perungalathur.html", "yoga classes in Perungalathur")
WOMEN = a("yoga-classes-near-me-for-women-chennai.html", "yoga classes for women")


def batches(bullets):
    return bullets(
        "<strong>5:30 am</strong> &mdash; 45 minutes, done before the day starts",
        "<strong>6:15 am</strong> &mdash; our busiest hour, mixed ages and abilities",
        "<strong>10:00 am</strong> &mdash; women only, taught by Karthika",
        "<strong>5:00 pm</strong> &mdash; the evening batch")


def price_line():
    return (f"Plans are monthly, five classes a week: {RS}{PRICES['g1']} per person, "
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
        ("Can I join the ladies batch online?",
         "Yes. Every batch, the ladies batch included, is also taught live online, "
         "and you can move between online and SSM Nagar as your week allows."),
        ("I have never done yoga. Can I still join?",
         "Yes. Most people who join have never done yoga before, and the practice is "
         "adjusted person by person."),
    ]
    w1 = {
        "slug": "yoga-for-homemakers-ladies-batch.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga for homemakers: the 10 am ladies batch",
        "meta": "A ladies-only yoga batch, 10 to 11 am, Monday to Friday, at SSM Nagar, New Perungalathur, or online. Made for homemakers in Tambaram and Selaiyur.",
        "standfirst": ("The tiffin is packed, the school van has gone, and the house is "
                       "quiet for a while. That is the hour our ladies-only batch was "
                       "made for."),
        "photo": "ima10",
        "short": [
            "The 10:00 to 11:00 am batch at SSM Nagar is for women only, Monday to Friday.",
            "Karthika teaches it. You can join in person or online.",
            "Plans start at " + RS + PRICES["g1"] + " a month, with a 2-day trial first.",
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
                "to fix the fridge. The ladies batch is also taught live online at the "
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
        ("Who teaches the ladies-only batch?",
         "Karthika. She teaches every batch at the SSM Nagar centre, including the "
         "10:00 to 11:00 am batch for women."),
        ("Is the teacher the same every day?",
         "At SSM Nagar, yes: Karthika takes all four batches, Monday to Friday."),
        ("Can I ask questions before I join?",
         "Yes. Message us on WhatsApp or call, and book the 2-day trial so you can see "
         "the class for yourself before you pay for a month."),
    ]
    w2 = {
        "slug": "lady-yoga-teacher-what-to-ask.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Want a lady yoga teacher? What to ask",
        "meta": "Want a woman yoga teacher and a women-only class? Questions to ask any centre, and our answer: Karthika's 10 am ladies batch at SSM Nagar.",
        "standfirst": ("Plenty of women would simply rather learn from a woman, in a "
                       "room of women. That is a reasonable thing to want, and a few "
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
                "so the ladies batch can be joined from home too. For the questions about "
                "messages and health details, our post on "
                + a("tell-your-yoga-teacher-about-health-privately.html",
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
         "Yes. The 10:00 to 11:00 am ladies batch is taught live online as well as at "
         "SSM Nagar, Monday to Friday."),
        ("Does the teacher see me in an online class?",
         "Yes. The online classes are live, so the teacher can see your posture and "
         "tell you what to change. That is the point of a live class over a recording."),
        ("What if I am not comfortable on camera?",
         "Tell us before you join and ask how the batch works. You can also come to SSM "
         "Nagar in person instead, on the same plan."),
    ]
    w3 = {
        "slug": "online-yoga-for-women-at-home-privacy.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Online yoga for women at home, kept private",
        "meta": "Live online yoga for women at home, including the 10 am ladies-only batch: how to set up so the camera shows your mat, not your house.",
        "standfirst": ("A live online class means a teacher can see you. Set up well, "
                       "they see your mat and your posture, and very little of your home "
                       "or your family."),
        "photo": "ima3",
        "short": [
            "Our online classes are live, so the teacher can watch your posture and correct it.",
            "Point the camera at your mat, not the room, and use earphones.",
            "The 10:00 to 11:00 am ladies-only batch is taught online too.",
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

            ("Why the ladies batch online", para(
                "If you would rather share the screen only with other women, join "
                + LADIES + ". It runs online at the same time as it runs at SSM Nagar, "
                "Monday to Friday, and Karthika teaches it. Many women choose it because "
                "it falls after the morning rush at home.",
                "If something about the online class makes you uneasy, say so before "
                "you join and ask how the batch works. Nothing stops you coming to SSM "
                "Nagar instead: online students can attend in person on the same plan.")),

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
        "slug": "tell-your-yoga-teacher-about-health-privately.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Tell your yoga teacher about PCOD, privately",
        "meta": "What to tell a yoga teacher about PCOD, thyroid, periods or pregnancy, how to say it privately, and what Happy Yogis keeps from your messages.",
        "standfirst": ("Your teacher needs to know a little about your health to adapt "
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
                "picker and plans only build a WhatsApp message with the centre, format "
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

    # ------------------------------------------------------------ local 1: Selaiyur
    l1_faq = [
        ("Is there a Happy Yogis class in Selaiyur itself?",
         "No. Our centres are in New Perungalathur. Selaiyur students come to SSM Nagar "
         "or join the same batches online."),
        ("Is there a women-only batch for Selaiyur students?",
         "Yes: the 10:00 to 11:00 am ladies batch at SSM Nagar, Monday to Friday, in person "
         "or online."),
        ("Can I switch between online and coming in?",
         "Yes, on the same plan. Plenty of students do online on busy days and come in on "
         "the others."),
    ]
    l1 = {
        "slug": "yoga-classes-for-selaiyur-in-person-or-online.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga classes for Selaiyur: in person or online",
        "meta": "Yoga classes for Selaiyur: come to SSM Nagar, New Perungalathur, or join the same live batches online. Ladies-only batch at 10 am. 2-day trial.",
        "standfirst": ("We do not have a centre in Selaiyur, and we would rather say so "
                       "up front. What we do have is a centre one train stop past "
                       "Tambaram, and every batch taught live online."),
        "photo": "ima4",
        "short": [
            "Our nearest centre to Selaiyur is SSM Nagar in New Perungalathur, open to everyone.",
            "Every batch, including the 10 to 11 am ladies-only batch, is also live online.",
            "You can mix: online on busy days, in person on the others, on one plan.",
        ],
        "body": [
            ("Two ways to practise from Selaiyur", para(
                "Selaiyur students practise with us in one of two ways. Some come to "
                "the centre at SSM Nagar in New Perungalathur. Others join the same "
                "batches online from home, taught live by the same teacher. Many do "
                "both, and the plan is the same price either way.")),

            ("Coming in to SSM Nagar", para(
                "From Selaiyur, the way in goes through Tambaram. By train, Perungalathur "
                "is the next stop after Tambaram on the Chengalpattu line, and SSM Nagar "
                "is close to the station. By road, it is down the GST Road past "
                "Tambaram. " + TAMB + " covers the journey in more detail, and "
                + PERU + " shows where both of our centres are.",
                "If you are coming in, the batch to pick depends on your day. The 6:15 am "
                "batch is our busiest, with every age from school children to retired "
                "members. The 5:00 pm batch has a lot of school and college students.")),

            ("For women in Selaiyur", para(
                LADIES[0].upper() + LADIES[1:] + " at SSM Nagar runs Monday to Friday. "
                "Karthika teaches it, and it is taught live online at the same time, so a "
                "woman in Selaiyur can join it from home without making the trip at all.")),

            ("Practising online", para(
                "The online classes are live, in Tamil and English, at all four batch "
                "times. The teacher can see you and correct you, which a recorded video "
                "cannot do. If the evening traffic through Tambaram is the reason you "
                "have not started, online takes that excuse away.")
             + batches(bullets)
             + para(price_line())),

            faq_section(l1_faq),
        ],
        "faq": l1_faq,
        "related": ("online-or-in-person-yoga-how-to-decide.html",
                    "Online or in person yoga? How to decide",
                    "When the room helps, when home is better, and why most people mix."),
    }

    # ------------------------------------------------------------ local 2: Tambaram students
    l2_faq = [
        ("Which batch suits college students?",
         "Most come to the 5:00 to 6:00 pm batch. If your timetable allows, the 5:30 and "
         "6:15 am batches are open to everyone too."),
        ("Is there a batch for women students?",
         "Yes. The 10:00 to 11:00 am batch at SSM Nagar is for women only, in person or "
         "online, if your timetable has a free morning."),
        ("What does it cost?",
         "A group plan is " + RS + PRICES["g1"] + " a month for five classes a week, the "
         "same online or in person. There is a 2-day trial first."),
    ]
    l2 = {
        "slug": "yoga-for-college-students-tambaram.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Yoga for Tambaram college students: 5 pm batch",
        "meta": "Yoga for Tambaram college students: the 5 pm batch at SSM Nagar, one train stop away, online in exam weeks, and a 10 am ladies-only batch.",
        "standfirst": ("Lectures end, the bus or train is crowded, and the evening "
                       "disappears into a phone. One hour of yoga on the way home is a "
                       "better use of it."),
        "photo": "ima21",
        "short": [
            "The 5:00 to 6:00 pm batch at SSM Nagar is where most of our school and college students come.",
            "Perungalathur is one train stop from Tambaram; the centre is near the station.",
            "Women students with a free morning can also take the 10 to 11 am ladies-only batch.",
        ],
        "body": [
            ("Why the 5 pm batch fills with students", para(
                "Tambaram is full of colleges and schools, and a lot of their students "
                "end up at our 5:00 pm batch. It fits after classes and before the "
                "evening's studying. Perungalathur is the next stop after Tambaram on "
                "the Chengalpattu line, and our SSM Nagar centre is close to the station, "
                "so it can sit on the way home rather than being a separate trip.")),

            ("What an hour gives you", para(
                "Every batch is a warm-up, asanas, pranayama and a few minutes of lying "
                "still at the end. For someone who sits through lectures all day, that "
                "means moving properly, breathing slowly for a while, and an hour with "
                "the phone put away.",
                "We will not promise better marks. What we can promise is an hour a day "
                "away from the desk and the screen, which is worth having in an exam "
                "year.")),

            ("Exam weeks and holidays", para(
                "When there is no time to travel, the same batch is taught live online. "
                "You can switch to online for exam weeks and come back to SSM Nagar "
                "afterwards, on the same plan.")),

            ("For women students", para(
                "If your timetable has a free morning, " + LADIES + " at SSM Nagar is "
                "another option. Karthika teaches it, Monday to Friday, in person or "
                "online. The 5:00 pm batch is open to everyone, women included.")),

            ("Joining", batches(bullets)
             + para(price_line() + " " + TAMB + " has more on getting here.")),

            faq_section(l2_faq),
        ],
        "faq": l2_faq,
        "related": ("morning-or-evening-yoga-class.html",
                    "Morning or evening yoga class?",
                    "The honest trade-off between the two, and how to pick."),
    }

    # ------------------------------------------------------------ local 3: seniors
    l3_faq = [
        ("Which batch suits seniors?",
         "The 6:15 am batch has the widest mix of ages, retired members included. Women "
         "can also join the 10:00 to 11:00 am ladies-only batch."),
        ("I have knee or joint pain. Can I still join?",
         "Often yes, with the practice adapted and support where it helps. Tell the "
         "teacher before you start, and check with your doctor first."),
        ("Can I practise from home?",
         "Yes. Every batch is also taught live online, so the teacher can still see you "
         "and correct you."),
    ]
    l3 = {
        "slug": "yoga-for-seniors-perungalathur.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Gentle yoga for seniors in Perungalathur",
        "meta": "Gentle yoga for seniors in Perungalathur, with chair and wall support: which SSM Nagar batch to pick, the 10 am ladies batch, and online classes.",
        "standfirst": ("You do not need to get down to the floor and back up gracefully "
                       "on the first day. A chair and a wall can do a lot of the work "
                       "while your legs and balance catch up."),
        "photo": "ima6",
        "short": [
            "Our seniors' practice is low-impact, with chair and wall support where it helps.",
            "The 6:15 am batch has every age, retired members included; women can also take the 10 am ladies batch.",
            "Tell the teacher about joints, blood pressure or surgery first, and check with your doctor.",
        ],
        "body": [
            ("What gentle means here", para(
                "Yoga for seniors at Happy Yogis is low-impact. Where it helps, a chair "
                "or the wall takes your weight or your balance, so the joints are not "
                "loaded and you can work on mobility and steadiness without worrying "
                "about falling. Poses are changed for you on the spot, and nobody is "
                "pushed past what their body will do that day.",
                "Our post on the " + a("wall-chair-pose-for-beginners-and-seniors.html",
                                        "wall chair pose")
                + " shows the kind of support we mean.")),

            ("Which batch to choose", para(
                "Retired members come to our SSM Nagar centre in New Perungalathur for "
                "the joint mobility and for the company. The 6:15 am batch has the "
                "widest mix: school children, people on their way to work, and retired "
                "members, side by side.",
                "Women who would rather not start at dawn can take " + LADIES + ", "
                "Monday to Friday. Karthika teaches it, as she teaches every batch at "
                "SSM Nagar.")),

            ("Before you start", para(
                "If you have knee or hip pain, blood pressure that is not under control, "
                "a heart condition, or you have had surgery recently, talk to your doctor "
                "before you begin and tell the teacher before your first class. Stop and "
                "sit down if you feel dizzy, short of breath or in pain.")),

            ("Getting here, or staying home", para(
                "SSM Nagar is close to Perungalathur railway station, and " + PERU
                + " has the details. If the journey is the problem, every batch is also "
                "taught live online, so the teacher can still see how you are moving.")
             + batches(bullets)
             + para(price_line())),

            faq_section(l3_faq),
        ],
        "faq": l3_faq,
        "related": ("yoga-for-good-health.html",
                    "Yoga for good health",
                    "What the evidence does and does not support."),
    }

    # ------------------------------------------------------------ local 4: families
    l4_faq = [
        ("How does the family plan work?",
         "Two people from the same home pay " + RS + PRICES["g2"] + " a month in total, and "
         "three pay " + RS + PRICES["g3"] + ". Every group plan is five classes a week, "
         "Monday to Friday."),
        ("Can children come with their parents?",
         "Yes. Children practise alongside their parents in the morning and evening "
         "batches."),
        ("Can two women from one home join the ladies batch?",
         "Yes. The 10:00 to 11:00 am batch is for women only and open to any woman, so a "
         "mother and daughter, or sisters, can both join it."),
    ]
    l4 = {
        "slug": "family-yoga-plans-tambaram-perungalathur-selaiyur.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "Family yoga near Tambaram and Selaiyur",
        "meta": "Family yoga from Tambaram, Perungalathur and Selaiyur: plans for two or three from one home, children with parents, and a 10 am ladies batch.",
        "standfirst": ("It is easier to keep going when someone at home is going too. "
                       "Our plans for two or three people from the same home are built "
                       "for exactly that."),
        "photo": "ima1",
        "short": [
            "Two from one home pay " + RS + PRICES["g2"] + " a month in total; three pay " + RS + PRICES["g3"] + ".",
            "Children practise alongside their parents in the morning and evening batches.",
            "Women in the family can take the 10 to 11 am ladies-only batch.",
        ],
        "body": [
            ("Why practise together", para(
                "Most people who stop yoga stop because the habit slips, not because "
                "they stop liking it. When a husband and wife, two sisters, or a parent "
                "and child go together, one of you usually gets the other out of the "
                "door on the mornings it is hard.")),

            ("The plans for one home", bullets(
                f"<strong>Two people</strong> &mdash; {RS}{PRICES['g2']} a month in total, "
                f"which saves {RS}{PRICES['save2']} against two single plans.",
                f"<strong>Three people</strong> &mdash; {RS}{PRICES['g3']} a month in total, "
                f"which saves {RS}{PRICES['save3']}.",
                "Every group plan is five classes a week, Monday to Friday, and the price "
                "is the same online or at the centre.")
             + para("See " + PLANS + " for the details, and start with a 2-day trial.")),

            ("Which batch for whom", para(
                "Children practise alongside their parents in the morning and evening "
                "batches. The 6:15 am batch has the widest mix of ages, from school "
                "children to retired members, and the 5:00 pm batch has a lot of school "
                "and college students.",
                LADIES[0].upper() + LADIES[1:] + " at SSM Nagar suits the women of the "
                "family, a mother and daughter or sisters, who want to practise among "
                "women. Karthika teaches it, Monday to Friday, in person or online. "
                "Family members do not have to come to the same batch.")),

            ("Coming from Tambaram, Perungalathur or Selaiyur", para(
                "SSM Nagar is in New Perungalathur, near the railway station, one stop "
                "past Tambaram, so families from Tambaram and Selaiyur can come down the "
                "GST Road or by train. "
                + TAMB + " and " + PERU + " have the directions. On days when getting "
                "everyone out is impossible, every batch is also taught live online.")
             + batches(bullets)),

            faq_section(l4_faq),
        ],
        "faq": l4_faq,
        "related": ("yoga-classes-for-children-perungalathur.html",
                    "Yoga classes for children in New Perungalathur",
                    "Children practise with the grown-ups, not away from them."),
    }

    return [w1, w2, w3, w4, l1, l2, l3, l4]
