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
from html import escape

from build import PHONE_HREF, PHONE_TEXT, WA, icon, wa
from content import BATCHES
from discovery import CENTRES, PARK

RUPEE = '<span class="pl-rs">&#8377;</span>'


def _t(tamil):
    return lambda ta, en: ta if tamil else en


def _plans(tamil):
    t = _t(tamil)
    month = t("மாதம்", "month")
    return [
        dict(key="solo", kind="group",
             name=t("குழு வகுப்பு, 1 நபர்", "Group class, 1 person"),
             price=f"{RUPEE}1,799", per=f"/ {month}", tag="",
             msg_price="₹1,799",
             note=t("வாரத்தில் 5 நாள், திங்கள் முதல் வெள்ளி.",
                    "5 classes a week, Monday to Friday.")),
        dict(key="duo", kind="group",
             name=t("ஒரே வீட்டிலிருந்து 2 பேர்", "2 people from the same home"),
             price=f"{RUPEE}3,449", per=f"/ {month}",
             tag=t(f"{RUPEE}149 சேமிப்பு", f"Save {RUPEE}149"),
             msg_price="₹3,449",
             note=t("இருவருக்கும் சேர்த்து. வாரத்தில் 5 நாள்.",
                    "Total for both of you. 5 classes a week.")),
        dict(key="trio", kind="group",
             name=t("ஒரே வீட்டிலிருந்து 3 பேர்", "3 people from the same home"),
             price=f"{RUPEE}5,099", per=f"/ {month}",
             tag=t(f"{RUPEE}298 சேமிப்பு", f"Save {RUPEE}298"),
             msg_price="₹5,099",
             note=t("மூவருக்கும் சேர்த்து. வாரத்தில் 5 நாள்.",
                    "Total for all three of you. 5 classes a week.")),
        dict(key="one", kind="one",
             name=t("ஒருவருக்கு ஒருவர், ஆன்லைன்", "One-on-one, online"),
             price=t(f"{RUPEE}5,999 <small>முதல்</small>", f"<small>from</small> {RUPEE}5,999"), per=f"/ {month}", tag="",
             msg_price="",
             note=t(f"வாரத்தில் 3 நாள் {RUPEE}5,999, 5 நாள் {RUPEE}6,499. 50 நிமிட வகுப்புகள்.",
                    f"{RUPEE}5,999 for 3 days a week, {RUPEE}6,499 for 5 days. 50-minute classes.")),
    ]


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
    india = t("இந்தக் கட்டணங்கள் இந்தியாவில் உள்ளவர்களுக்கு. வெளிநாட்டிலிருந்து சேர விரும்பினால் WhatsApp-ல் கேளுங்கள்.",
              "These prices are for students in India. Joining from abroad? Ask us on WhatsApp.")

    return f'''    <!-- Monthly plans and the WhatsApp plan enquiry (plans.py). -->
    <section id="plans" aria-labelledby="plans-h" class="pl-band py-16 lg:py-24">
        <div class="max-w-6xl mx-auto px-5 sm:px-8">
            <div class="max-w-2xl">
                <p class="lbl">{lbl}</p>
                <h2 id="plans-h" class="mt-3 text-d2 text-ink">{heading}</h2>
                <p class="mt-5 text-[17px] leading-relaxed text-ink/75">{lede}</p>
            </div>

            <div class="pl mt-10" data-plans data-wa="{WA}" {data}>
                <div class="pl-step">
                    <p class="tb-step__l"><span class="tp-n" aria-hidden="true">1</span>{t("திட்டத்தைத் தேர்ந்தெடுங்கள்", "Pick your plan")}</p>
                    <ul class="pl-cards" role="list">{''.join(cards)}</ul>
                    <p class="pl-same">{icon("check", "w-4 h-4")}<span>{same}</span></p>
                    <p class="pl-fine">{india}</p>
                </div>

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
        </div>
    </section>
'''
