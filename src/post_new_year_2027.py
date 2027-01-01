"""Two New Year posts written 1 January 2027 at yas's request: one for women,
one for parents of children, each about a resolution that lasts, with the
monthly packs mentioned near the end as a way to start.

Rules kept on purpose:
- yas: "It should not be like a promotional post ... for women, children to
  have new resolution ... and we help for that." So the posts are mostly
  practical advice; the packs come in one section near the end.
- No "offer", "sale", "discount" or deadline: the packs are at their usual
  prices (plans.PRICES). NEW_YEAR_LINE below is the one place to change if
  yas gives a real New Year price.
- Only site facts: content.BATCHES, the women-only 10 am batch taught by
  Karthika, children in any batch except that one, the 2-day trial, packs in
  plans.PRICES, same price online or in person, each person on a family pack
  picks any batch. Readers are sent to SSM Nagar or online, never Park 63.
- Benefits stay modest; health conditions go to the teacher and a doctor.
"""
from plans import PRICES

LINK = 'class="text-blue font-medium hover:underline"'
RS = "&#8377;"
DATE, DATE_TEXT = "2027-01-01", "1 January 2027"

# The sentence that introduces the packs. Kept neutral on purpose: the prices
# are the usual ones, so nothing here promises a New Year discount.
NEW_YEAR_LINE = "January is a good month to start, and the packs are simple."


def a(href, text):
    return f'<a href="{href}" {LINK}>{text}</a>'


PACKS = a("/#packs", "the packs section")


def batches(bullets):
    return bullets(
        "<strong>5:30 am</strong> &mdash; 45 minutes, done before the day starts",
        "<strong>6:15 am</strong> &mdash; our busiest hour, mixed ages, children welcome",
        "<strong>10:00 am</strong> &mdash; women only, taught by a woman teacher, Karthika",
        "<strong>5:00 pm</strong> &mdash; the evening batch, easy to reach after school")


def make(para, bullets, photo, qa):
    def faq_section(pairs):
        return ("Questions people ask", qa(pairs))

    # ------------------------------------------------------------ women
    w_faq = [
        ("I have never done yoga. Is a New Year start too ambitious?",
         "No. Most people who join us have never done yoga before, and the practice "
         "is adjusted for each person. Start with the 2-day trial and see how it feels."),
        ("What if I cannot leave the house some mornings?",
         "Every batch, the 10 am women-only batch included, is also taught live online "
         "at the same time, so you can join from home on those days. The price is the "
         "same online or at the centre."),
        ("Can my daughter or my mother start with me?",
         f"Yes. Two people from the same home pay {RS}{PRICES['g2']} a month in total, "
         f"three pay {RS}{PRICES['g3']}. Each of you can pick any batch, but children "
         "cannot join the 10 am batch, which is for women only."),
    ]
    women = {
        "slug": "new-year-resolution-for-women-an-hour-for-yourself.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "New Year resolution for women: an hour for you",
        "meta": ("A New Year resolution women can keep: one fixed hour for yourself, "
                 "how to make it stick, and a women-only yoga batch in Perungalathur "
                 "or online."),
        "standfirst": ("Most resolutions ask you to do more. This one asks you to take "
                       "something back: one hour, at the same time each weekday, that "
                       "belongs only to you."),
        "photo": "ima14",
        "short": [
            "Resolutions last when they are small, fixed to a time, and shared with someone.",
            "An hour of movement for yourself, five mornings a week, fits all three.",
            "If yoga is your pick, our 10 to 11 am batch is for women only, in person or online.",
        ],
        "body": [
            ("Why most resolutions are gone by February", para(
                "Look at the resolutions that fade first: get fit, eat better, take care "
                "of myself. They are real wishes, but they have no time, no shape and no "
                "finish line, so they lose every day to the things that do: lunch boxes, "
                "office calls, a parent's hospital visit, homework.",
                "Many women also make resolutions that are really for everyone else. The "
                "house, the children, the job. Those matter. But a year where you come "
                "last every single day is hard to keep up, and most of us feel it by "
                "March.")),

            ("Make it small and give it a time", para(
                "The resolutions that last tend to look the same. Keep yours to one "
                "thing, and set it up like this:")
             + bullets(
                "<strong>One thing, not five.</strong> Pick the one change you would be "
                "glad of in December.",
                "<strong>A fixed time.</strong> \"Every weekday at 10\" survives a busy "
                "week far better than \"when I get time\".",
                "<strong>Someone who expects you.</strong> A friend, a sister, a teacher, "
                "a group. It is easier to skip a promise to yourself than one to another person.",
                "<strong>Count showing up.</strong> Track the days you turned up, not the "
                "kilos or the inches. The results follow the days.",
                "<strong>A plan for bad days.</strong> Decide now what the smaller version "
                "is: ten minutes at home instead of an hour out.")),

            ("An hour for yourself is not selfish", para(
                "Taking an hour for your own body and mind is not taking it from your "
                "family. It is what lets you keep giving the rest of the day. An hour "
                "that sits on the timetable like any other appointment is also much "
                "easier to protect than one you hope will turn up.",
                "It does not have to be yoga. A walk, a swim, a class, a quiet hour with "
                "a book all count. What matters is that it is regular and that it is yours.")),

            ("Why yoga is a good fit", para(
                "Yoga asks for very little to begin: a mat and loose clothes. An hour "
                "covers a warm-up, asanas, pranayama (breathing practice) and a few "
                "minutes of lying still at the end, so you work the body and rest the "
                "mind in the same sitting. Many people find they feel steadier through "
                "the day and sleep better once it becomes a habit.",
                "If you have PCOD, a thyroid condition, knee or back trouble, or you are "
                "pregnant or recently delivered, tell the teacher before you start and "
                "check with your doctor too. "
                + a("women-only-yoga-pcod-tell-your-teacher.html",
                    "Telling your teacher about PCOD")
                + " explains how to bring it up. Starting later in life? "
                + a("yoga-for-women-over-40.html", "Yoga for women over 40")
                + " is a gentle place to begin.")),

            ("If you would like to start with us", para(
                "Our 10:00 to 11:00 am batch at SSM Nagar, New Perungalathur, is for "
                "women only, Monday to Friday, taught by a woman teacher, Karthika. It "
                "comes after the morning rush is over, which is why homemakers and women "
                "on shifts choose it. It is also taught live online at the same time. "
                "The other batches are open to women too:")
             + batches(bullets)
             + para(NEW_YEAR_LINE + " They are monthly, five classes a week: "
                    f"{RS}{PRICES['g1']} for one person, {RS}{PRICES['g2']} for two from "
                    f"the same home, or {RS}{PRICES['g3']} for three, so a sister, "
                    "daughter or mother can start the year with you. The price is the "
                    "same online or at the centre. See " + PACKS + ", or try a 2-day "
                    "trial first: message us on WhatsApp and we will book you into a batch.")),

            faq_section(w_faq),
        ],
        "faq": w_faq,
        "related": ("women-only-yoga-classes-10am-batch.html",
                    "Women-only yoga classes: the 10 am batch",
                    "The hour our women-only batch was made for."),
    }

    # ------------------------------------------------------------ kids
    k_faq = [
        ("Is there a separate children's batch?",
         "No. Children practise in the same class as the adults, often next to a "
         "parent. They can join any batch except the 10 am one, which is for women only."),
        ("Can a parent and child start together?",
         f"Yes. Two people from the same home pay {RS}{PRICES['g2']} a month in total, "
         f"three pay {RS}{PRICES['g3']}. Each of you can pick any batch, so you can "
         "practise side by side or at different times."),
        ("Is my child old enough?",
         "Message us on WhatsApp with your child's age and we will tell you honestly "
         "whether a mixed class suits them yet. The 2-day trial is a good way to find out."),
    ]
    kids = {
        "slug": "new-year-resolutions-for-kids-one-small-habit.html",
        "date": DATE, "date_text": DATE_TEXT,
        "title": "New Year resolutions for kids: one small habit",
        "meta": ("New Year resolution ideas for children, how parents can help them "
                 "stick, and where yoga fits. Classes near Tambaram and Selaiyur, "
                 "or online."),
        "standfirst": ("Children make resolutions the way grown-ups do: big, exciting and "
                       "forgotten by the second week of school. Help your child pick one "
                       "small thing, and do it with them."),
        "photo": "ima8",
        "short": [
            "Let your child choose one small, daily resolution, not a list.",
            "Tie it to something they already do, and do it with them.",
            "Children can join any of our batches except the 10 am women-only one.",
        ],
        "body": [
            ("Resolutions children can actually keep", para(
                "A good resolution for a child is small enough to do on a tired school "
                "day and clear enough that they know when it is done. A few that work "
                "well:")
             + bullets(
                "Put the phone or tablet away half an hour before bed.",
                "Ten minutes of stretching or play outdoors before school.",
                "Two minutes of slow breathing before starting homework.",
                "Going to bed at the same time on school nights.",
                "Practising one skill a little every day: a balance, a song, a page of reading.")
             + para("Notice that none of these is \"become a topper\" or \"stop using the "
                    "phone\". Big goals are fine to dream about, but the small daily "
                    "ones are the ones children get to tick off.")),

            ("How to help them keep it", bullets(
                "<strong>Let them choose.</strong> A resolution your child picked is one "
                "they will want to keep. Offer two or three ideas and let them decide.",
                "<strong>Attach it to a routine.</strong> After brushing teeth, before "
                "homework, when the school van drops them. A fixed moment does the "
                "remembering for them.",
                "<strong>Make it visible.</strong> A calendar on the fridge with a tick "
                "for every day they did it.",
                "<strong>Do it with them.</strong> Children copy what they see. If the "
                "phones go away at nine, yours goes too.",
                "<strong>Praise the effort.</strong> \"You did it five days this week\" "
                "means more than \"you are so good\".",
                "<strong>Expect missed days.</strong> Missing one day is normal. Just "
                "start again the next day.")),

            ("Where yoga fits", para(
                "Yoga ticks several of those boxes at once. It is an hour with no screen, "
                "at the same time each day, with small goals a child can see themselves "
                "reach: holding a balance for a few more seconds, touching the toes for "
                "the first time. Balance poses ask for attention, and the few minutes of "
                "lying still at the end are practice at being calm on purpose.",
                "It is not a cure for anything, and no child should be pushed into a "
                "pose. If your child has a health condition, speak to the teacher and "
                "your doctor first. "
                + a("kids-yoga-parent-guide.html", "Kids yoga: a parent's safe-start guide")
                + " covers what to check, and "
                + a("children-yoga-poses-at-home.html", "yoga poses for children at home")
                + " has a few to try together this week.")),

            ("If you would like to start with us", para(
                "There is no separate children's batch at our SSM Nagar centre in New "
                "Perungalathur. Children practise in the same class as the adults, often "
                "next to a parent, and they can join any batch except the 10 am one, "
                "which is for women only. Some of our young students have gone on to "
                "perform on stage, which "
                + a("kids-yoga-students-on-stage.html", "our stage post")
                + " tells the story of.")
             + batches(bullets)
             + para(NEW_YEAR_LINE + " They are monthly, five classes a week: "
                    f"{RS}{PRICES['g1']} for one person, {RS}{PRICES['g2']} for two from "
                    f"the same home, or {RS}{PRICES['g3']} for three. A parent and child "
                    "on a family pack can each pick any batch, and every batch is also "
                    "taught live online for the days getting out is hard. See "
                    + PACKS + ", or start with a 2-day trial: message us on WhatsApp "
                    "and we will book you in.")),

            faq_section(k_faq),
        ],
        "faq": k_faq,
        "related": ("mother-and-child-yoga-family-packs.html",
                    "Yoga for mothers and children: family packs",
                    "Practising together, and which batch suits whom."),
    }

    return [women, kids]
