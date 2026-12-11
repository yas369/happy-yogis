"""Shared English and Tamil controls for finding and requesting a batch."""
from html import escape

from build import PHONE_HREF, PHONE_TEXT, wa
from content import BATCHES, REVIEWS

CENTRES = (("ssm", "SSM Nagar", "எஸ்.எஸ்.எம். நகர்"),
           ("park", "Park 63", "பார்க் 63"))
PARK = ("05:30", "5:30 &ndash; 6:30 am", "60 min", "Everyone", "")


def select(label, key, options):
    choices = "".join(f'<option value="{value}">{text}</option>' for value, text in options)
    return f'<label class="block text-sm font-medium text-ink">{label}<select data-{key} class="mt-1 block min-h-[44px] w-full rounded border border-line bg-paper px-3 text-base">{choices}</select></label>'


def batch_panel(tamil=False):
    time_label = "இந்திய நேரம் (IST)" if tamil else "India Standard Time (IST)"
    all_online = "அனைத்து நேரங்களிலும் ஆன்லைன் வகுப்புகள் உண்டு." if tamil else "Every batch is available online."
    regular = "பொது விடுமுறை நாட்களில் வகுப்புகள் இல்லை." if tamil else "Regular weekday timetable. Closed on public holidays."
    rows = []
    for key, en_name, ta_name in CENTRES:
        rows.append(f'<li class="mt-4 px-3 text-sm font-semibold text-ink" data-schedule-centre="{key}">{ta_name if tamil else en_name}</li>')
        for index, (start, time, duration, who, _) in enumerate(BATCHES if key == "ssm" else [PARK]):
            time = time.replace("am", "காலை").replace("pm", "மாலை") if tamil else time
            if tamil:
                who = "பெண்கள் மட்டும்" if who == "Ladies only" else "அனைவருக்கும்"
                duration = duration.replace(" min", " நிமிடம்")
            rows.append(f'''<li data-schedule-centre="{key}">
                <a class="batch slot group w-full text-left" href="#enquire" data-pick-batch="{key}-{index}" data-centre="{key}" data-start="{start}">
                    <span class="slot__t">{time}</span><span class="pill pill--quiet">{who}</span><span class="slot__m">{duration}</span>
                </a></li>''')
    return f'''<div data-trial-schedule>
        <p class="mx-3 mt-2 text-sm text-muted">{time_label}. {regular} {all_online}</p>
        <div class="mx-3 mt-3" data-enhanced hidden>
            {select("மையம்" if tamil else "Centre", "schedule-filter", [(key, ta if tamil else en) for key, en, ta in CENTRES])}
            <p class="mt-2 text-sm text-muted" data-next-batch role="status"></p>
        </div>
        <ul class="mt-3">{''.join(rows)}</ul>
        <div class="mx-3 mt-4 border-t border-line pt-3">
            <a href="#enquire" data-online-batches class="inline-flex min-h-[44px] items-center font-medium text-blue underline">
                {"ஆன்லைன் வகுப்பைப் பற்றி கேளுங்கள்" if tamil else "Ask about an online batch"}
            </a>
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
    msg = ("வணக்கம் Happy Yogis! இரண்டு நாள் அறிமுக வகுப்பு பற்றி அறிய விரும்புகிறேன்."
           if tamil else "Hello Happy Yogis! I'd like to ask about the 2-day trial.")
    return f'''<div class="mt-6 max-w-lg" data-trial-picker data-message="{escape(msg, quote=True)}"
                  data-empty-batch="{any_time}">
        <p class="text-sm text-muted">{intro}</p>
        <div class="mt-4 grid gap-3 sm:grid-cols-2" data-enhanced hidden>
            {select(centre, "trial-centre", [(key, ta if tamil else en) for key, en, ta in CENTRES])}
            {select(mode, "trial-mode", [("onsite", onsite), ("online", online)])}
            <div class="sm:col-span-2">{select(batch, "trial-batch", [("", any_time)])}</div>
        </div>
        <div class="mt-4 flex flex-wrap items-center gap-4">
            <a data-trial-link class="inline-flex min-h-[44px] items-center rounded bg-[#126B33] px-5 py-2 font-medium text-white hover:bg-[#0e5629]"
               href="{wa(msg)}" target="_blank" rel="noopener noreferrer">{cta}</a>
            <a href="{PHONE_HREF}" class="underline">{call} {PHONE_TEXT}</a>
        </div>
        <p class="mt-3 text-sm text-muted">{hint}</p>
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
    if any(word in slug for word in ("festival", "challenge", "navaratri", "beach", "new-yoga-centre", "international-yoga-day", "workshop")):
        return "studio"
    if any(word in slug for word in ("back-pain", "weight-loss", "women-over-40", "good-health",
                                     "mind-relaxation", "nidra")):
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
