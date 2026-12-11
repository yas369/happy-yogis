"""Yoga nidra and NSDR: a guide to the practice, written 11 December 2026.

Keyword choice (Semrush, India, December 2026): "yoga nidra" ~18,100 searches a
month, with "NSDR" and "yoga nidra steps" rising. It is a practice topic, so it
does not compete with the Perungalathur location page.

Citations (added 11 December 2026 at yas's request) each back only the line
they sit in: the PubMed review "The Origin and Clinical Relevance of Yoga
Nidra" (Sleep and Vigilance, 2022) for the history, the not-sleep point and the
mild-not-severe anxiety finding; NCCIH for safety and for relaxation alone not
being promising for sleep; CDC for the seven-hour figure.
It claims no yoga nidra class: the centre's own pages say only that every
batch ends with pranayama and a few minutes lying still.
"""

SLUG = "yoga-nidra-nsdr-guide.html"

OL = ('mt-4 space-y-2.5 text-[16px] leading-relaxed text-ink/80 '
      'list-decimal pl-5 marker:text-muted')
LINK = 'class="text-blue font-medium hover:underline"'


def steps(*items):
    lis = "\n".join(f"                <li>{t}</li>" for t in items)
    return f'            <ol class="{OL}">\n{lis}\n            </ol>'


def make(para, bullets, cite):
    return {
        "slug": SLUG,
        "date": "2026-12-11",
        "date_text": "11 December 2026",
        "title": "Yoga nidra (NSDR): what it is, how to do it",
        "meta": ("What yoga nidra is, why it is trending as NSDR (non-sleep deep rest), "
                 "and a simple 20-minute way to try it at home. From Happy Yogis, Chennai."),
        "standfirst": ("Twenty minutes on the floor, awake but completely at rest. What the "
                       "internet now calls NSDR, and how to try it at home."),
        "photo": "ima4",
        "reviewed_by": "Karthika",
        "short": [
            "Yoga nidra is guided rest, lying down, staying just awake.",
            "NSDR, non-sleep deep rest, is a newer name for the same kind of rest.",
            "It is rest, not sleep, and not a treatment for anything.",
        ],
        "body": [
            ("Why everyone is suddenly talking about NSDR", para(
                "Yoga nidra is a guided practice done lying down, in which the body rests "
                "completely while the mind stays just awake. NSDR, short for non-sleep deep "
                "rest, is the newer name the internet has given to the same kind of rest.",
                "If your feed has told you to &ldquo;reset your nervous system&rdquo; lately, "
                "you have met NSDR. The term spread through podcasts and short videos as a "
                "quick way to recover from a bad night, or from a long day of screens and "
                "doom-scrolling.",
                "Take away the new name and what is left is old. Lying still, moving your "
                "attention slowly through the body and letting the breath settle is something "
                "yoga has taught for a long time. In Tamil it is called "
                '<span lang="ta">யோக நித்திரை</span>, yoga sleep, which is a fair '
                "description of how it feels.",
                "We think the trend is mostly a good thing. A practice that asks you to put "
                "the phone down and lie still for twenty minutes is hard to argue with. Be "
                "wary only of the promises that come attached to it, which we come to below.")),

            ("What yoga nidra actually is", para(
                "Parts of the practice are very old, but the version most people learn today "
                "was set out in the 1960s in the writings of Swami Satyananda Saraswati of "
                "the Bihar School of Yoga, as "
                + cite("pubmed_nidra", "a 2022 review of its history and research")
                + " describes. It is always guided: a teacher, or a recording, "
                "talks you through each stage, and your only job is to follow the voice "
                "without trying hard.",
                "It is not meditation in the sitting-up, hold-one-thought sense, and it is "
                "not sleep. The aim is to stay somewhere in between: awake enough to hear the "
                "instructions, relaxed enough that the body stops holding on. That awareness of "
                "the room around you is what researchers use to tell it apart from sleep.")),

            ("Yoga nidra steps: a 20-minute practice at home",
             para("Lie on your back on a mat or a rug, with a thin pillow under your head "
                  "and a light sheet if the fan is on. Let your feet fall apart and your arms "
                  "rest a little away from your sides, palms up. Then work through these "
                  "stages, slowly.")
             + "\n" + steps(
                "<strong>Settle (2 minutes).</strong> Notice the floor under you. Let the "
                "breath go at its own pace.",
                "<strong>Sankalpa (1 minute).</strong> Choose a short, positive sentence, "
                "such as &ldquo;I am calm and steady&rdquo;. Say it silently three times. "
                "Keep the same one for a few weeks.",
                "<strong>Moving through the body (6 minutes).</strong> Take your attention "
                "through the body one part at a time: right thumb, each finger, palm, wrist, "
                "up the arm, down the right side and the right leg. Repeat on the left, then "
                "the back, the front and the face. Name each part silently and move on. You "
                "are not relaxing it, only noticing it.",
                "<strong>Counting the breath (4 minutes).</strong> Count breaths backwards "
                "from 27 to 1. If you lose count, start again from 27, without any fuss.",
                "<strong>Opposites (3 minutes).</strong> Recall a feeling of heaviness, then "
                "lightness. Warmth, then coolness. Move between them a few times.",
                "<strong>Sankalpa again (1 minute).</strong> Repeat your sentence three times.",
                "<strong>Coming back (3 minutes).</strong> Notice the sounds in the room. "
                "Move your fingers and toes, roll onto your right side, and sit up slowly.")
             + "\n" + para(
                "If you would rather be guided, any recorded yoga nidra in English or Tamil "
                "that follows roughly these stages will do. On a busy day, a ten-minute "
                "version of the first three stages and the last two is fine.")),

            ("Can yoga nidra replace sleep?", para(
                "No. It is rest, not sleep, and twenty minutes on the floor does not make up "
                "for a short night. Adults need at least seven hours of sleep a day, "
                + cite("cdc_sleep", "according to the US CDC") + ". What it can give you is a pause in the day that leaves "
                "you calmer than you started.",
                "Plenty of people use it in bed to wind down at night and fall asleep part "
                "way through. That is fine. If you want it as a daytime practice, do it on a "
                "mat rather than in bed, so you stay with it to the end.")),

            ("What it can and cannot do", para(
                "Most people come away from yoga nidra feeling calmer and less wound up, and "
                "many find it an easier way into meditation than sitting still. Those are "
                "real, and worth twenty minutes.",
                "The research is small but encouraging. Studies gathered in "
                + cite("pubmed_nidra", "the 2022 review")
                + " found it eased mild anxiety and low mood, though the same benefit was not "
                "shown for severe anxiety or depression.",
                "What it does not do is cure a sleep disorder, lower your cortisol on demand "
                "or treat anxiety or depression, whatever a video promises. "
                + cite("nccih_relax", "NCCIH notes")
                + " that relaxation techniques on their own do not look especially promising "
                "for sleep problems. If your sleep or your mood has been poor for weeks, talk "
                "to a doctor. Yoga nidra can sit alongside their advice, not take its place.",
                "Relaxation practices like this are generally safe for healthy people. The same "
                "NCCIH page mentions rare problems in people with epilepsy, some mental health "
                "conditions, or a history of trauma or abuse, so check with your doctor first "
                "if any of those apply to you.")),

            ("When to practise, and the usual mistakes", bullets(
                "<strong>Best time:</strong> after work before dinner, on a slow afternoon, "
                "or in bed at night.",
                "<strong>Trying too hard:</strong> you are not meant to relax on command. "
                "Follow the voice and let the rest happen.",
                "<strong>A new sankalpa every day:</strong> pick one sentence and stay with it.",
                "<strong>Skipping the way back up:</strong> sitting up suddenly after deep "
                "rest can leave you light-headed. Take the roll to the side.")),

            ("Yoga nidra and your yoga class", para(
                "Every batch at Happy Yogis ends with pranayama and a few minutes lying "
                "still. That closing rest is the short cousin of yoga nidra, and plenty of "
                "students say it is the part they came back for.",
                f'If you are new, <a href="what-happens-in-your-first-yoga-class.html" {LINK}>'
                "What happens in your first yoga class</a> walks through the whole hour. For "
                "a shorter routine you can do anywhere, see "
                f'<a href="yoga-for-mind-relaxation.html" {LINK}>Yoga for mind relaxation: a '
                "10-minute routine</a>. If you are fitting practice around work, "
                f'<a href="morning-or-evening-yoga-class.html" {LINK}>Morning or evening? '
                "Choosing your batch</a> and "
                f'<a href="how-often-should-you-do-yoga.html" {LINK}>How many days a week '
                "should you do yoga?</a> are good next reads.")),
        ],
        "related": ("yoga-for-mind-relaxation.html",
                    "Yoga for mind relaxation: a 10-minute routine",
                    "Ten minutes of slow breathing, gentle movement and rest you can do anywhere."),
    }
