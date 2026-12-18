#!/usr/bin/env python3
"""Write /llms.txt: a plain-text summary of Happy Yogis for AI assistants.

ChatGPT, Gemini, Claude and Perplexity read pages as text. Most facts on the
site already sit in plain HTML and JSON-LD, but a short file with the batch
times, the ladies-only batch, prices, centres and the main pages in one place
is the easiest thing for them to quote correctly (llms.txt convention,
https://llmstxt.org). Every value comes from content.py, plans.py and the
post lists, so it cannot drift from the pages.
"""
import html
import os
import re

import content as C
import plans
import blog
import ta_posts

OUT = os.environ.get("HAPPY_YOGIS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = C.BASE
P, A = plans.PRICES, plans.ABROAD


def plain(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()


def build():
    ssm, park = C.CENTRE["ssm"], C.CENTRE["sriram"]
    batch_lines = "\n".join(f"- {plain(t)} ({dur}): {plain(who)}. {plain(note)}"
                            for _, t, dur, who, note in C.BATCHES)
    posts = "\n".join(f"- [{plain(p['title'])}]({BASE}/{p['slug']}): {plain(p['meta'])}"
                      for p in blog.newest_first())
    ta = "\n".join(f"- [{plain(p['title'])}]({BASE}/ta/{p['slug']})" for p in ta_posts.POSTS)
    faqs = "\n".join(f"- {plain(q)} {plain(a)}" for q, a in C.FAQS)
    return f"""# Happy Yogis Yoga Centre

> Yoga classes in New Perungalathur, Chennai, Tamil Nadu, India, for people in Perungalathur, Tambaram, Selaiyur and along the GST Road. Small weekday group batches at the SSM Nagar centre, a ladies-only batch from 10:00 to 11:00 am, and every batch also taught live online in Tamil and English.

## Key facts

- Ladies-only batch: 10:00 to 11:00 am, Monday to Friday, at SSM Nagar, taught by {ssm['teacher']}. Women only. Join in person or live online.
- Children: can join any batch except the 10:00 to 11:00 am women-only batch. There is no separate children's batch; they practise alongside the adults.
- Centres: {plain(ssm['street'])}, Chennai {ssm['postal']} ({plain(ssm['access'])}; {plain(ssm['batches'])}; teacher {ssm['teacher']}). {plain(park['name'])}, {plain(park['street'])} ({plain(park['access'])}; {plain(park['batches'])}; teacher {park['teacher']}).
- SSM Nagar is near Perungalathur railway station, one stop from Tambaram on the Chengalpattu suburban line, off the GST Road.
- Opening hours: {plain(C.HOURS_TEXT)}. {plain(C.CLOSED_TEXT)}.
- Phone and WhatsApp: {ssm['phone_text']} (SSM Nagar and enquiries). Park 63: {park['phone_text']}.
- Online: live classes at all four SSM Nagar batch times, same teachers, the teacher can see your posture. Online students may also attend in person at SSM Nagar.
- Every class: warm-up, asanas, pranayama (breathing practice) and closing relaxation.
- Trial: a 2-day trial, booked on WhatsApp.

## SSM Nagar batches (Monday to Friday)

{batch_lines}

## Prices (monthly, five classes a week, same price online or in person)

- One person: Rs {P['g1']} a month.
- Two people from the same home: Rs {P['g2']} a month in total.
- Three people from the same home: Rs {P['g3']} a month in total.
- On a pack for two or three, each person can attend any batch (the 10:00 to 11:00 am batch is women only).
- One-on-one online (50 minutes): Rs {P['o3']} a month for 3 days a week, Rs {P['o5']} a month for 5 days a week.
- Students living outside India: one-on-one online only, US${A['o3']} a month for 3 days a week, US${A['o5']} a month for 5 days a week; a trial of 2 classes for US${A['trial']}.
- Details: {BASE}/#packs

## Main pages

- [Home]({BASE}/): batches, packs, teachers, centres and FAQ.
- [Yoga classes in Perungalathur]({BASE}/yoga-classes-perungalathur.html)
- [Yoga classes near Tambaram and Selaiyur]({BASE}/yoga-classes-tambaram.html)
- [Yoga classes for women]({BASE}/yoga-classes-near-me-for-women-chennai.html): the ladies-only batch.
- [FAQ]({BASE}/faq.html)
- [Reviews]({BASE}/reviews.html)
- [Privacy policy]({BASE}/privacy-policy.html)
- [Tamil home page]({BASE}/ta/index.html)

## Questions people ask

{faqs}

## Journal (English)

{posts}

## Journal (Tamil)

{ta}
"""


if __name__ == "__main__":
    with open(os.path.join(OUT, "llms.txt"), "w") as f:
        f.write(build())
    print("llms.txt written")
