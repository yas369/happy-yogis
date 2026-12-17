"""Monthly plans and the WhatsApp plan enquiry, for the English and Tamil homes.

Every price and plan here was set by the owner (via yas, 17 Dec 2026):
  - every plan is monthly; group plans are 5 classes a week, Monday to Friday
  - group class, 1 person: Rs 1,799 a month
  - group class, 2 people from the same home: Rs 3,449 a month (saves Rs 149)
  - group class, 3 people from the same home: Rs 5,099 a month (saves Rs 298)
    (prices changed on 17 Dec 2026; the owner keeps the ...99 pattern)
  - one-on-one online (yas, 17 Dec 2026): Rs 5,999 a month for 3 classes a
    week, Rs 6,499 a month for 5 classes a week; the visitor sends an enquiry
  - one-on-one classes are 50 minutes
  - these rupee prices are for India; there are no overseas prices yet,
    so none are shown
Do not add plans, discounts or prices that the owner has not given.

The visitor taps through the options and the page builds a WhatsApp message to
the SSM Nagar number from those choices. Without JavaScript the plans still
read as plain content and the button opens a general plans message.
"""
from datetime import datetime, timedelta, timezone
from html import escape

from build import PHONE_HREF, PHONE_TEXT, WA, icon, wa
from content import BATCHES
from discovery import CENTRES, PARK

RUPEE = '<span class="pl-rs">&#8377;</span>'

# The same prices as plain figures, for the chat helper (src/chat.py), which
# shows on every page and so cannot read them off the plans section. Keep in
# step with the cards below when a price changes.
PRICES = dict(g1="1,799", g2="3,449", g3="5,099", save2="149", save3="298",
              o3="5,999", o5="6,499")

# Students who live outside India (yas, 17 Dec 2026): one-on-one only, in US
# dollars a month, "169 for 3 classes per week and 189 for five days per
# week", plus a trial pack of 2 classes for $19, one per student. Kept apart
# from the Indian plans; yas: "Don't mention as foreigners or something."
ABROAD = dict(trial="19", o3="169", o5="189")

# "Happy sale" banner (yas, 17 Dec 2026: "Happy sale, the prices may get higher
# after this week"; the end was set as 24 Dec). It ships hidden and the script
# shows it only until the end of 24 Dec IST, so it never shows a stale sale;
# a build after that date leaves it out of the page altogether.
SALE_ENDS = datetime(2026, 12, 25, tzinfo=timezone(timedelta(hours=5, minutes=30)))


def _t(tamil):
    return lambda ta, en: ta if tamil else en


def _plans(tamil):
    t = _t(tamil)
    month = t("மாதம்", "month")
    return [
        dict(key="solo", kind="group",
             name=t("குழு வகுப்பு, 1 நபர்", "Group class, 1 person"),
             price=f'{RUPEE}<span class="pl-amt">1,799</span>', per=f"/ {month}", tag="",
             msg_price="₹1,799",
             note=t("வாரத்தில் 5 நாள், திங்கள் முதல் வெள்ளி.",
                    "5 classes a week, Monday to Friday.")),
        dict(key="duo", kind="group",
             name=t("ஒரே வீட்டிலிருந்து 2 பேர்", "2 people from the same home"),
             price=f'{RUPEE}<span class="pl-amt">3,449</span>', per=f"/ {month}",
             tag=t(f"{RUPEE}149 சேமிப்பு", f"Save {RUPEE}149"),
             msg_price="₹3,449",
             note=t("இருவருக்கும் சேர்த்து. வாரத்தில் 5 நாள்.",
                    "Total for both of you. 5 classes a week.")),
        dict(key="trio", kind="group",
             name=t("ஒரே வீட்டிலிருந்து 3 பேர்", "3 people from the same home"),
             price=f'{RUPEE}<span class="pl-amt">5,099</span>', per=f"/ {month}",
             tag=t(f"{RUPEE}298 சேமிப்பு", f"Save {RUPEE}298"),
             msg_price="₹5,099",
             note=t("மூவருக்கும் சேர்த்து. வாரத்தில் 5 நாள்.",
                    "Total for all three of you. 5 classes a week.")),
        dict(key="one", kind="one",
             name=t("ஒருவருக்கு ஒருவர், ஆன்லைன்", "One-on-one, online"),
             price=t(f'{RUPEE}<span class="pl-amt">5,999</span> <small>முதல்</small>', f'<small>from</small> {RUPEE}<span class="pl-amt">5,999</span>'), per=f"/ {month}", tag="",
             msg_price="",
             note=t(f"வாரத்தில் 3 நாள் {RUPEE}5,999, 5 நாள் {RUPEE}6,499. 50 நிமிட வகுப்புகள்.",
                    f"{RUPEE}5,999 for 3 days a week, {RUPEE}6,499 for 5 days. 50-minute classes.")),
    ]


def _compare(tamil):
    """How the plans differ, from the same facts the cards and the timetable
    show. Nothing here is new: prices from _plans(), batch lengths from
    content.BATCHES and discovery.PARK, one-on-one terms from yas (17 Dec)."""
    t = _t(tamil)
    month = t("/ மாதம்", "/ month")
    group = t("குழு வகுப்பு, 45–60 நிமிடம்", "Group batch, 45–60 min")
    solo = t("நீங்களும் ஆசிரியரும் மட்டும், 50 நிமிடம்", "Just you and the teacher, 50 min")
    where_g = t("எஸ்.எஸ்.எம். நகர், பார்க் 63 (குடியிருப்போர் மட்டும்) அல்லது ஆன்லைன்",
                "SSM Nagar, Park 63 (residents only) or online")
    where_o = t("ஆன்லைன்", "Online")
    when_g = t("வகுப்பு நேர அட்டவணைப்படி", "Set batch times")
    when_o = t("உங்களுக்கு வசதியான நேரம்", "A time that suits you")
    rows = [
        (t("குழு, 1 நபர்", "Group, 1 person"), "1,799", "", t("வாரத்தில் 5 நாள்", "5 days a week"), group, when_g, where_g),
        (t("ஒரே வீட்டிலிருந்து 2 பேர்", "2 from the same home"), "3,449", t(f"{RUPEE}149 சேமிப்பு", f"Save {RUPEE}149"),
         t("வாரத்தில் 5 நாள்", "5 days a week"), group, when_g, where_g),
        (t("ஒரே வீட்டிலிருந்து 3 பேர்", "3 from the same home"), "5,099", t(f"{RUPEE}298 சேமிப்பு", f"Save {RUPEE}298"),
         t("வாரத்தில் 5 நாள்", "5 days a week"), group, when_g, where_g),
        (t("ஒருவருக்கு ஒருவர், 3 நாள்", "One-on-one, 3 days"), "5,999", "", t("வாரத்தில் 3 நாள்", "3 days a week"), solo, when_o, where_o),
        (t("ஒருவருக்கு ஒருவர், 5 நாள்", "One-on-one, 5 days"), "6,499", "", t("வாரத்தில் 5 நாள்", "5 days a week"), solo, when_o, where_o),
    ]
    heads = (t("திட்டம்", "Plan"), t("கட்டணம்", "Price"), t("நாட்கள்", "Days"),
             t("வகுப்பு", "Class"), t("நேரம்", "Time"), t("எங்கே", "Where"))
    body = []
    for name, price, save, days, kind, when, where in rows:
        save_html = f'<span class="pl-tag">{save}</span>' if save else ""
        body.append(f'''<tr>
                            <th scope="row">{name}</th>
                            <td data-l="{heads[1]}"><span class="pl-cmp__price">{RUPEE}{price}</span> <span class="pl-cmp__per">{month}</span>{save_html}</td>
                            <td data-l="{heads[2]}">{days}</td>
                            <td data-l="{heads[3]}">{kind}</td>
                            <td data-l="{heads[4]}">{when}</td>
                            <td data-l="{heads[5]}">{where}</td>
                        </tr>''')
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    title = t("திட்டங்களுக்கு இடையிலான வேறுபாடு", "How the plans differ")
    return f'''<div class="pl-cmp">
                    <h3 class="pl-cmp__h">{title}</h3>
                    <div class="pl-cmp__wrap">
                    <table class="pl-cmp__t">
                        <thead><tr>{th}</tr></thead>
                        <tbody>{"".join(body)}</tbody>
                    </table>
                    </div>
                </div>'''


def _chip(group, value, label, sub="", pressed=False, extra=""):
    """A tap-to-pick chip. The WhatsApp message reads only the <span>."""
    small = f"<small>{sub}</small>" if sub else ""
    return (f'<button type="button" class="pl-chip" data-pl-{group}="{value}" '
            f'aria-pressed="{str(pressed).lower()}"{extra}><span>{label}</span>{small}</button>')


def _batches(tamil):
    """(centre key, value, label, who) for every batch, from the same data the
    timetable uses, so the times cannot drift from the schedule above."""
    out = []
    for key, _, _ in CENTRES:
        for index, (_, time, _, who, *_rest) in enumerate(BATCHES if key == "ssm" else [PARK]):
            label = time.replace("&ndash;", "–")
            if tamil:
                label = label.replace("am", "காலை").replace("pm", "மாலை")
                who = {"Ladies only": "பெண்கள் மட்டும்",
                       "Park 63 residents": "குடியிருப்போர் மட்டும்"}.get(who, "")
            else:
                who = {"Ladies only": "Ladies only",
                       "Park 63 residents": "Residents only"}.get(who, "")
            out.append((key, f"{key}-{index}", label, who))
    return out


def _sale(tamil):
    if datetime.now(timezone.utc) >= SALE_ENDS:
        return ""
    t = _t(tamil)
    return (f'<p class="pl-sale" data-pl-sale data-ends="{SALE_ENDS.isoformat()}" hidden>'
            f'<span class="pl-sale__tag">{t("ஹேப்பி சேல்", "Happy sale")}</span>'
            f'<span>{t("டிசம்பர் 24-க்குப் பிறகு கட்டணங்கள் உயரலாம்.", "Prices may go up after Dec 24.")}</span></p>')


def _abroad(tamil):
    """Plans for students who live outside India (see ABROAD). One-on-one
    online only, in US dollars, each card opening its own WhatsApp message."""
    t = _t(tamil)
    A = ABROAD
    month = t("/ மாதம்", "/ month")
    hello = t("வணக்கம் Happy Yogis! நான் இந்தியாவுக்கு வெளியே இருக்கிறேன். ஒருவருக்கு ஒருவர் ஆன்லைன் வகுப்புகள் பற்றி அறிய விரும்புகிறேன்.",
              "Hello Happy Yogis! I live outside India and I'd like to ask about one-on-one online classes.")
    plan_w, country_w = t("திட்டம்", "Plan"), t("நாடு", "Country")
    cards = [
        (t("அறிமுகத் தொகுப்பு", "Trial pack"), A["trial"], "",
         t("2 ஒருவருக்கு ஒருவர் வகுப்புகள். ஒருவருக்கு ஒரு முறை மட்டும்.", "2 one-on-one classes. One per student."),
         t(f"அறிமுகத் தொகுப்பு, 2 வகுப்புகள் (${A['trial']})", f"Trial pack, 2 classes (${A['trial']})")),
        (t("வாரத்தில் 3 நாள்", "3 days a week"), A["o3"], month,
         t("ஒருவருக்கு ஒருவர், ஆன்லைன்.", "One-on-one, online."),
         t(f"வாரத்தில் 3 நாள் (மாதம் ${A['o3']})", f"3 days a week (${A['o3']} a month)")),
        (t("வாரத்தில் 5 நாள்", "5 days a week"), A["o5"], month,
         t("ஒருவருக்கு ஒருவர், ஆன்லைன்.", "One-on-one, online."),
         t(f"வாரத்தில் 5 நாள் (மாதம் ${A['o5']})", f"5 days a week (${A['o5']} a month)")),
    ]
    ask = icon("message-circle", "w-4 h-4") + t("WhatsApp-ல் கேளுங்கள்", "Ask on WhatsApp")
    items = ""
    for name, price, per, note, msg in cards:
        link = wa(hello + "\n" + plan_w + ": " + msg + "\n" + country_w + ": ")
        items += f"""
                    <li class="pl-ab__card">
                        <p class="pl-ab__name">{name}</p>
                        <p class="pl-ab__price"><span class="pl-amt">${price}</span> <span class="pl-ab__per">{per}</span></p>
                        <p class="pl-ab__note">{note}</p>
                        <a class="pl-ab__cta" href="{link}" target="_blank" rel="noopener noreferrer">{ask}</a>
                    </li>"""
    return f"""<div class="pl-ab" id="plans-abroad">
                <h3 class="pl-ab__h">{t("இந்தியாவுக்கு வெளியே இருந்து கற்கிறீர்களா?", "Learning from outside India?")}</h3>
                <p class="pl-ab__lede">{t("உங்களுக்கும் ஆசிரியருக்கும் மட்டுமான ஆன்லைன் வகுப்புகள், உங்கள் நேரத்துக்கு ஏற்ப. கட்டணம் அமெரிக்க டாலரில்.",
                                           "One-on-one classes online, just you and your teacher, at times set around you. Prices in US dollars.")}</p>
                <ul class="pl-ab__cards" role="list">{items}
                </ul>
            </div>"""


def plans_section(tamil=False):
    t = _t(tamil)
    plans = _plans(tamil)

    cards = []
    for i, p in enumerate(plans):
        tag = f'<span class="pl-tag">{p["tag"]}</span>' if p["tag"] else ""
        cards.append(f'''<li><button type="button" class="pl-card" data-pl-plan="{p["key"]}" data-kind="{p["kind"]}"
                data-label="{escape(p["name"], quote=True)}" data-price="{p["msg_price"]}" aria-pressed="false">
                <span class="pl-card__top"><span class="pl-card__name">{p["name"]}</span>{tag}</span>
                <span class="pl-card__price">{p["price"]}<span class="pl-card__per">{p["per"]}</span></span>
                <span class="pl-card__note">{p["note"]}</span>
                <span class="pl-card__pick" aria-hidden="true">{icon("check", "w-4 h-4")}</span>
            </button></li>''')

    # Park 63 is for Park 63 residents only (yas, 17 December 2026). The
    # note sits in the chip's <small>, so the WhatsApp message, which reads
    # only the <span>, still just says "Park 63".
    centre_subs = {"park": t("குடியிருப்போர் மட்டும்", "Residents only")}
    centre_chips = "".join(
        _chip("centre", key, ta if tamil else en, centre_subs.get(key, ""), pressed=False)
        for key, en, ta in CENTRES)
    centre_chips += _chip("centre", "online", t("ஆன்லைன்", "Online"),
                          t("வீட்டிலிருந்தே", "From home"))

    batch_chips = "".join(
        _chip("batch", value, label, who, extra=f' data-centre="{key}"')
        for key, value, label, who in _batches(tamil))
    batch_chips += _chip("batch", "any", t("இன்னும் முடிவு செய்யவில்லை", "Not sure yet"),
                         extra=' data-centre="all"')

    # One-on-one prices per week (yas, 17 Dec 2026). data-price goes into
    # the WhatsApp message; the <small> shows it on the chip.
    count_chips = "".join(
        _chip("count", v, l, f"{RUPEE}{p} / {t('மாதம்', 'month')}" if p else "",
              extra=f' data-price="₹{p}"' if p else "")
        for v, l, p in (
            ("3", t("வாரத்தில் 3 நாள்", "3 days a week"), "5,999"),
            ("5", t("வாரத்தில் 5 நாள்", "5 days a week"), "6,499"),
            ("any", t("பேசி முடிவு செய்வோம்", "Let's discuss"), "")))
    time_chips = "".join(_chip("time", v, l) for v, l in (
        ("morning", t("காலை", "Morning")),
        ("afternoon", t("மதியம்", "Afternoon")),
        ("evening", t("மாலை", "Evening")),
        ("any", t("எப்போதும் சரி", "Flexible"))))

    words = {
        "hello": t("வணக்கம் Happy Yogis!", "Hello Happy Yogis!"),
        "group": t("மாதாந்திர குழு வகுப்பில் சேர விரும்புகிறேன்.",
                   "I'd like to join the monthly group class."),
        "one": t("ஒருவருக்கு ஒருவர் ஆன்லைன் வகுப்புகள் பற்றி அறிய விரும்புகிறேன்.",
                 "I'd like to ask about one-on-one online sessions."),
        "plan": t("திட்டம்", "Plan"),
        "month": t("/ மாதம்", "a month"),
        "centre": t("மையம்", "Centre"),
        "batch": t("வகுப்பு நேரம்", "Batch"),
        "count": t("வகுப்புகள்", "Classes"),
        "time": t("விருப்பமான நேரம்", "Preferred time"),
        "name": t("பெயர்", "Name"),
        "fallback": t("வணக்கம் Happy Yogis! உங்கள் மாதாந்திர திட்டங்கள் பற்றி அறிய விரும்புகிறேன்.",
                      "Hello Happy Yogis! I'd like to ask about your monthly plans."),
        "ready": t("உங்கள் செய்தி தயார்", "Your message is ready"),
        "pick": t("தொடங்க ஒரு திட்டத்தைத் தேர்ந்தெடுங்கள்.", "Pick a plan to start."),
    }
    data = " ".join(f'data-w-{k}="{escape(v, quote=True)}"' for k, v in words.items())

    lbl = t("மாதாந்திர திட்டங்கள்", "Monthly plans")
    heading = t("உங்களுக்கு ஏற்ற திட்டத்தைத் தேர்ந்தெடுங்கள்", "Choose a plan that fits you")
    lede = t("ஒவ்வொரு திட்டமும் மாதாந்திரம். குழு வகுப்புகள் வாரத்தில் 5 நாள், திங்கள் முதல் வெள்ளி வரை. "
             "தேர்வுகளைத் தொட்டால் WhatsApp செய்தி தானாகத் தயாராகும்.",
             "Every plan is monthly. Group classes run 5 days a week, Monday to Friday. "
             "Tap your choices and we will write the WhatsApp message for you.")
    same = t("ஆன்லைனிலும் மையத்திலும் ஒரே கட்டணம். ஆன்லைன் வகுப்புகள் அனைவருக்கும்; ஆன்லைனில் சேர்ந்தவர்கள் "
             "எஸ்.எஸ்.எம். நகருக்கு நேரில் வந்தும் பயிற்சி செய்யலாம். பார்க் 63 யோகா அறை " + "பார்க் 63 குடியிருப்போருக்கு மட்டும்" + ".",
             "Same price online or at the centre. Online classes are open to everyone, and if you join "
             "online you can come to SSM Nagar in person too. The Park 63 room is for Park 63 residents only.")
    india = t('இந்தக் கட்டணங்கள் இந்தியாவில் உள்ளவர்களுக்கு. இந்தியாவுக்கு வெளியே இருந்து கற்கிறீர்களா? <a href="#plans-abroad">உங்களுக்கான திட்டங்கள் கீழே</a>.',
              'These prices are for students in India. Learning from outside India? <a href="#plans-abroad">Your plans are below</a>.')

    return f'''    <!-- Monthly plans and the WhatsApp plan enquiry (plans.py). -->
    <section id="plans" aria-labelledby="plans-h" class="pl-band py-16 lg:py-24"><div class="pl-glow" aria-hidden="true"></div>
        <div class="max-w-6xl mx-auto px-5 sm:px-8">
            <div class="max-w-2xl">
                <p class="lbl">{lbl}</p>
                <h2 id="plans-h" class="mt-3 text-d2 text-ink">{heading}</h2>
                <p class="mt-5 text-[17px] leading-relaxed text-ink/75">{lede}</p>
            </div>

            <div class="pl mt-10" data-plans data-wa="{WA}" {data}>
                <div class="pl-step">
                    <p class="tb-step__l"><span class="tp-n" aria-hidden="true">1</span>{t("திட்டத்தைத் தேர்ந்தெடுங்கள்", "Pick your plan")}</p>
                    {_sale(tamil)}
                    <ul class="pl-cards" role="list">{''.join(cards)}</ul>
                    <p class="pl-same">{icon("check", "w-4 h-4")}<span>{same}</span></p>
                    <p class="pl-fine">{india}</p>
                </div>

                {_compare(tamil)}

                <div class="pl-builder card" data-enhanced hidden>
                    <div class="pl-flow" data-pl-flow="group" hidden>
                        <div class="pl-step">
                            <p class="tb-step__l"><span class="tp-n" aria-hidden="true">2</span>{t("எங்கே சேர விரும்புகிறீர்கள்?", "Where would you like to join?")}</p>
                            <div class="pl-chips" role="group" aria-label="{t("மையம்", "Centre")}">{centre_chips}</div>
                        </div>
                        <div class="pl-step">
                            <p class="tb-step__l"><span class="tp-n" aria-hidden="true">3</span>{t("வகுப்பு நேரத்தைத் தேர்ந்தெடுங்கள்", "Pick a batch")}</p>
                            <div class="pl-chips pl-chips--batch" role="group" aria-label="{t("வகுப்பு நேரம்", "Batch")}">{batch_chips}</div>
                            <p class="pl-fine">{t("இந்திய நேரம் (IST).", "India Standard Time (IST).")}</p>
                        </div>
                    </div>

                    <div class="pl-flow" data-pl-flow="one" hidden>
                        <div class="pl-step">
                            <p class="tb-step__l"><span class="tp-n" aria-hidden="true">2</span>{t("வாரத்துக்கு எத்தனை நாள்?", "How many days a week?")}</p>
                            <div class="pl-chips" role="group" aria-label="{words["count"]}">{count_chips}</div>
                        </div>
                        <div class="pl-step">
                            <p class="tb-step__l"><span class="tp-n" aria-hidden="true">3</span>{t("எந்த நேரம் உங்களுக்கு வசதி?", "What time suits you?")}</p>
                            <div class="pl-chips" role="group" aria-label="{words["time"]}">{time_chips}</div>
                        </div>
                    </div>

                    <div class="pl-step" data-pl-namestep hidden>
                        <label class="tb-step__l" for="pl-name-{'ta' if tamil else 'en'}"><span class="tp-n" aria-hidden="true">4</span>{t("உங்கள் பெயர் (விருப்பம்)", "Your name (optional)")}</label>
                        <input id="pl-name-{'ta' if tamil else 'en'}" class="pl-input" type="text" data-pl-name autocomplete="name" maxlength="60"
                               placeholder="{t("உங்கள் பெயர்", "Your name")}">
                    </div>

                    <div class="pl-preview" aria-live="polite">
                        <p class="pl-preview__l">{icon("message-circle", "w-4 h-4")}<span data-pl-status>{words["pick"]}</span></p>
                        <p class="pl-preview__msg" data-pl-preview></p>
                    </div>
                </div>

                <div class="pl-actions">
                    <a data-pl-link class="pl-cta" href="{wa(words["fallback"])}" target="_blank" rel="noopener noreferrer">{icon("message-circle", "w-5 h-5")}{t("WhatsApp-ல் அனுப்பவும்", "Send on WhatsApp")}</a>
                    <a href="{PHONE_HREF}" class="tp-call border font-medium">{icon("phone", "w-4 h-4")}{t("அழைக்கவும்", "Call")} {PHONE_TEXT}</a>
                </div>
                <p class="tp-hint">{t("WhatsApp திறந்ததும் Send-ஐ அழுத்தவும். மைய உரிமையாளர் உங்களுக்கு பதிலளிப்பார்.",
                                       "WhatsApp opens with your message typed in. Press Send and the centre owner will reply.")}</p>
            </div>

            {_abroad(tamil)}
        </div>
    </section>
'''
