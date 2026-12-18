"""Shared English and Tamil controls for finding and requesting a batch."""
from html import escape

from build import PHONE_HREF, PHONE_TEXT, icon, wa
from content import BATCHES, REVIEWS

CENTRES = (("ssm", "SSM Nagar", "எஸ்.எஸ்.எம். நகர்"),
           ("park", "Park 63", "பார்க் 63"))
# Park 63 residents only (yas, 17 December 2026). Online is open to all.
PARK = ("05:30", "5:30 &ndash; 6:30 am", "60 min", "Park 63 residents", "")


def select(label, key, options, step=None):
    choices = "".join(f'<option value="{value}">{text}</option>' for value, text in options)
    number = f'<span class="tp-n" aria-hidden="true">{step}</span>' if step else ""
    return (f'<label class="tp-field">{number}<span class="tp-field__l">{label}</span>'
            f'<select data-{key} class="tp-select">{choices}</select></label>')


def batch_panel(tamil=False):
    """The timetable as something to tap: pick a centre, then tap a batch row
    to open the trial request. Each row carries a Request cue on the right, so
    it reads as a button, and "next today" is a small tag, never a highlight
    that looks like a selection."""
    t = (lambda ta, en: ta if tamil else en)
    time_label = t("இந்திய நேரம் (IST)", "India Standard Time (IST)")
    all_online = t("அனைத்து நேரங்களிலும் ஆன்லைன் வகுப்புகள் உண்டு.", "Every batch is available online.")
    regular = t("பொது விடுமுறை நாட்களில் வகுப்புகள் இல்லை.", "Regular weekday timetable. Closed on public holidays.")
    step1 = t("மையத்தைத் தேர்ந்தெடுங்கள்", "Choose your centre")
    step2 = t("ஒரு வகுப்பு நேரத்தைத் தொட்டு, அறிமுக வகுப்பைக் கேளுங்கள்", "Tap a batch to book your trial")
    go = t("டிரையல் புக் செய்ய", "Book trial")
    next_tag = t("அடுத்த வகுப்பு இன்று", "Next today")
    subs = {"ssm": t("நான்கு வகுப்புகளும்", "All four batches"), "park": t("காலை 5:30 · குடியிருப்போர் மட்டும்", "5:30 am · residents only")}
    rows = []
    for key, en_name, ta_name in CENTRES:
        rows.append(f'<li class="tb-centre" data-schedule-centre="{key}">{ta_name if tamil else en_name}</li>')
        for index, (start, time, duration, who, _) in enumerate(BATCHES if key == "ssm" else [PARK]):
            time = time.replace("am", "காலை").replace("pm", "மாலை") if tamil else time
            if tamil:
                who = {"Ladies only": "பெண்கள் மட்டும்",
                       "Park 63 residents": "பார்க் 63 குடியிருப்போர்"}.get(who, "அனைவருக்கும்")
                duration = duration.replace(" min", " நிமிடம்")
            rows.append(f'''<li data-schedule-centre="{key}">
                <a class="tb-row" href="#enquire" data-pick-batch="{key}-{index}" data-centre="{key}" data-start="{start}">
                    <span class="tb-row__info"><span class="slot__t">{time}</span>
                        <span class="tb-row__meta"><span class="pill pill--quiet">{who}</span><span class="slot__m">{duration}</span><span class="tb-row__next">{next_tag}</span></span></span>
                    <span class="tb-row__go">{go}{icon('chevron-right', 'w-4 h-4')}</span>
                </a></li>''')
    seg = "".join(f'<button type="button" class="tb-seg__b" data-centre-choice="{key}" aria-pressed="{str(key == "ssm").lower()}">'
                  f'<span>{ta if tamil else en}</span><small>{subs[key]}</small></button>' for key, en, ta in CENTRES)
    return f'''<div data-trial-schedule class="tb">
        <p class="tb-note">{time_label}. {regular} {all_online}</p>
        <div class="tb-step" data-enhanced hidden>
            <p class="tb-step__l"><span class="tp-n" aria-hidden="true">1</span>{step1}</p>
            <div class="tb-seg" role="group" aria-label="{step1}">{seg}</div>
        </div>
        <div class="tb-step">
            <p class="tb-step__l"><span class="tp-n" aria-hidden="true" data-enhanced hidden>2</span>{step2}</p>
            <p class="tb-status" data-next-batch role="status"></p>
            <ul class="tb-list">{''.join(rows)}</ul>
        </div>
        <div class="tb-alt">
            <span>{t("ஆன்லைனில் சேர விருப்பமா?", "Prefer to join from home?")}</span>
            <a href="#enquire" data-online-batches class="tb-ghost border font-medium">{icon('message-circle', 'w-4 h-4')}{t("ஆன்லைன் வகுப்பைப் பற்றி கேளுங்கள்", "Ask about an online batch")}</a>
        </div>
    </div>'''


def trial_picker(tamil=False):
    label = ("மையம்", "வகுப்பு முறை", "விருப்பமான நேரம்", "நேர விருப்பம் இல்லை",
             "மையத்தில்", "ஆன்லைன்", "WhatsApp-ல் விசாரிக்கவும்", "அழைக்கவும்",
             "WhatsApp திறந்த பிறகு செய்தியை அனுப்பவும். மைய உரிமையாளர் உங்களுக்கு பதிலளிப்பார்.",
             "விடுபட்டுள்ள நேரங்களை அறிய மைய உரிமையாளரிடம் கேளுங்கள்.") if tamil else (
             "Centre", "Class format", "Preferred batch", "No preference",
             "At the centre", "Online", "Ask on WhatsApp", "Call",
             "Press Send in WhatsApp to submit your enquiry. The centre owner will reply.",
             "Ask the centre owner to confirm availability.")
    centre, mode, batch, any_time, onsite, online, cta, call, hint, intro = label
    summary = "நீங்கள் கேட்பது" if tamil else "You are asking about"
    msg = ("வணக்கம் Happy Yogis! இரண்டு நாள் அறிமுக வகுப்பு பற்றி அறிய விரும்புகிறேன்."
           if tamil else "Hello Happy Yogis! I'd like to ask about the 2-day trial.")
    return f'''<div class="tp mt-6 max-w-lg" data-trial-picker data-message="{escape(msg, quote=True)}"
                  data-empty-batch="{any_time}" data-summary-label="{summary}">
        <p class="tp-intro">{intro}</p>
        <div class="tp-fields" data-enhanced hidden>
            {select(centre, "trial-centre", [(key, ta if tamil else en) for key, en, ta in CENTRES], 1)}
            {select(mode, "trial-mode", [("onsite", onsite), ("online", online)], 2)}
            {select(batch, "trial-batch", [("", any_time)], 3)}
        </div>
        <p class="tp-summary" data-trial-summary aria-live="polite" hidden></p>
        <div class="tp-actions">
            <a data-trial-link class="tp-cta"
               href="{wa(msg)}" target="_blank" rel="noopener noreferrer">{icon('message-circle', 'w-5 h-5')}{cta}</a>
            <a href="{PHONE_HREF}" class="tp-call border font-medium">{icon('phone', 'w-4 h-4')}{call} {PHONE_TEXT}</a>
        </div>
        <p class="tp-hint">{hint}</p>
    </div>'''


def hero_review(tamil=False):
    """A short excerpt from an owner-supplied review, or its labelled translation."""
    name = "Anitha Jaganathan"
    excerpt = "Karthika mam makes everyone feel welcome, no matter their level."
    if not any(r["name"] == name and excerpt in r["text"] for r in REVIEWS):
        return ""
    if tamil:
        excerpt = "எந்த நிலையில் இருந்தாலும், அனைவரையும் கார்த்திகா மேம் அன்புடன் வரவேற்கிறார்."
        label = "Google மதிப்புரை · தமிழாக்கம்"
    else:
        label = "Google review"
    return f'''<figure class="hero-review">
        <blockquote><p>&ldquo;{excerpt}&rdquo;</p></blockquote>
        <figcaption>{name} <span aria-hidden="true">&middot;</span> {label}</figcaption>
    </figure>'''


def trial_dialog(tamil=False):
    title = "இரண்டு நாள் அறிமுக வகுப்பு" if tamil else "Request a 2-day trial"
    close = "மூடு" if tamil else "Close"
    return f'''<dialog class="trial-dialog" data-trial-dialog aria-labelledby="trial-dialog-title">
        <div class="trial-dialog__heading">
            <h2 id="trial-dialog-title">{title}</h2>
            <button type="button" data-trial-close>{close}</button>
        </div>
        <div data-trial-dialog-slot></div>
    </dialog>'''


TOPICS = (("all", "All posts", "அனைத்தும்"), ("start", "Starting yoga", "யோகா தொடங்க"),
          ("health", "Health and rest", "உடல்நலமும் ஓய்வும்"),
          ("kids", "Kids", "குழந்தைகள்"), ("timing", "Class timings", "வகுப்பு நேரங்கள்"),
          ("studio", "Studio news", "மையச் செய்திகள்"))


def post_topic(slug):
    if any(word in slug for word in ("kids", "children", "child")):
        return "kids"
    if any(word in slug for word in ("festival", "challenge", "navaratri", "beach", "new-yoga-centre", "international-yoga-day", "workshop", "small-group")):
        return "studio"
    if any(word in slug for word in ("back-pain", "weight-loss", "women-over-40", "good-health",
                                     "mind-relaxation", "nidra", "legs-up-the-wall", "savasana",
                                     "seniors", "health-privately")):
        return "health"
    if any(word in slug for word in ("morning", "evening", "often", "before-work")):
        return "timing"
    return "start"


def topic_buttons(slugs, tamil=False):
    groups = {post_topic(slug) for slug in slugs}
    buttons = "".join(f'<button type="button" data-topic-filter="{key}" class="filter min-h-[44px] rounded-full border border-line px-4 text-sm" aria-pressed="{str(key == "all").lower()}">{ta if tamil else en}</button>'
                      for key, en, ta in TOPICS if key == "all" or key in groups)
    label = "கட்டுரை தலைப்புகள்" if tamil else "Journal topics"
    return f'<div data-journal-topics data-enhanced hidden class="mt-6 flex flex-wrap gap-2" role="group" aria-label="{label}">{buttons}</div>'


def article_contents(sections, tamil=False):
    if len(sections) < 4:
        return ""
    title = "இந்தக் கட்டுரையில்" if tamil else "In this article"
    links = "".join(f'<li><a class="underline" href="#article-section-{i}">{heading}</a></li>'
                    for i, (heading, _) in enumerate(sections, 1))
    return f'<nav class="mt-8 rounded border border-line bg-sand p-5" aria-label="{title}"><p class="font-medium">{title}</p><ol class="mt-3 grid gap-2 text-sm">{links}</ol></nav>'
