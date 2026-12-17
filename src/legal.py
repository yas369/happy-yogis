#!/usr/bin/env python3
"""Generate both languages of the privacy notice and enrolment terms."""
from pathlib import Path

from build import BASE, PHONE_HREF, PHONE_TEXT, SCRIPT, footer, head, nav, wa
import ta_pages as ta

ROOT = Path(__file__).resolve().parent.parent

PRIVACY = [
    ("enquiries", "Trial and class enquiries",
     "The website lets you choose a centre, format and batch. These choices are included in a prefilled message when you open WhatsApp. Happy Yogis receives your WhatsApp contact details and the message when you send it. If you leave your phone number or email in the website's chat helper so the centre can get back to you, it is saved in the centre's Google Sheet (with your country, if you live outside India) and the owner gets an email about it. Otherwise the website does not store your enquiry. Avoid including medical details in your initial message. If you need an accommodation, ask the owner how to discuss it privately with the teacher."),
    ("messages", "Who handles enquiries and how long they stay",
     "The centre owner handles enquiries to answer questions, discuss enrolment and arrange classes. Disappearing messages are enabled for WhatsApp enquiries. The timer shown in the chat controls when messages disappear there. Saved copies and records needed to manage enrolment may remain separately. Ask the owner about a specific message or record."),
    ("analytics", "Analytics and directions",
     "Google Analytics loads only if you enable it in Analytics settings below. It uses cookies and collects page, interaction, browser and device information to help us understand how visitors use the site. Google uses connection information to provide the service. The same setting also loads Microsoft Clarity, which records how pages are scrolled and clicked, including session replays, to help us improve the site. You can change your choice at any time. The site stores your preference in your browser. When you open WhatsApp or Google Maps, those services handle information under their own privacy policies."),
    ("children", "Children and class photographs",
     "Parents or guardians should contact us on behalf of children. We obtain parental permission before publishing children’s photos. Ask the owner about permissions or to request removal of a photograph from the website."),
    ("requests", "Contact the owner about your data",
     "To ask what information we have about you, request a correction or deletion, change a photo permission, or raise a privacy concern, contact the centre owner on WhatsApp, by phone, or in person. We may ask enough information to confirm which record is yours."),
]

TERMS = [
    ("trial", "Ask about a trial or enrolment",
     "Contact the centre owner directly on WhatsApp, by phone, or in person at SSM Nagar (or at Park 63, if you live there). The owner can explain the 2-day trial, confirm availability, and help you choose a centre, batch and format. Choosing a batch on the website starts an enquiry. Your place is confirmed when the centre owner confirms it."),
    ("payments", "Ask before paying",
     "Ask the centre owner about fees, what the class includes, payment, cancellations, missed classes, rescheduling, and any refund arrangements before you enrol or pay. The owner can explain what applies to your chosen batch or arrangement."),
    ("participation", "Taking part in classes",
     "You can ask about joining in person or online. If you are joining online, use a clear space where you can practise safely. Parents or guardians should speak to the owner before enrolling a child. Tell your instructor privately about any limitations relevant to taking part and ask how a pose can be adapted."),
    ("health", "Health and safety",
     "Yoga involves physical movement and may need to be adapted to your circumstances. Practise within your comfort and stop if you feel pain or unwell. Seek advice from a qualified healthcare professional if you are unsure whether to take part. Class guidance and website articles provide general information and do not replace medical advice."),
]

PRIVACY_TA = [
    ("enquiries", "அறிமுக வகுப்பு மற்றும் பிற விசாரணைகள்",
     "மையம், வகுப்பு முறை, நேரம் ஆகியவற்றைத் தேர்ந்தெடுக்கலாம். WhatsApp திறக்கும்போது இவை செய்தியில் சேர்க்கப்படும். நீங்கள் செய்தியை அனுப்பிய பிறகு உங்கள் WhatsApp தொடர்பு விவரங்களும் செய்தியும் Happy Yogis மையத்துக்குக் கிடைக்கும். மையம் உங்களைத் தொடர்புகொள்ள இணையதள உதவியில் உங்கள் தொலைபேசி எண் அல்லது மின்னஞ்சலைக் கொடுத்தால், அது மையத்தின் Google Sheet-ல் சேமிக்கப்படும் (இந்தியாவுக்கு வெளியே இருந்தால் உங்கள் நாட்டுடன்); உரிமையாளருக்கு மின்னஞ்சல் அறிவிப்பும் வரும். இல்லையெனில் இந்த இணையதளம் உங்கள் விசாரணையைச் சேமிப்பதில்லை. ஆரம்பச் செய்தியில் மருத்துவ விவரங்களைச் சேர்க்க வேண்டாம். தனிப்பட்ட தேவைகளை ஆசிரியரிடம் எப்படித் தெரிவிப்பது என்று உரிமையாளரிடம் கேளுங்கள்."),
    ("messages", "விசாரணைகளை யார் கையாள்கிறார்கள்",
     "விசாரணைகளுக்குப் பதிலளிக்கவும் வகுப்புகளில் சேர உதவவும் மைய உரிமையாளர் செய்திகளைக் கையாள்கிறார். WhatsApp விசாரணைகளில் தானாக மறையும் செய்திகள் இயக்கப்பட்டுள்ளன. உரையாடலில் காட்டப்படும் காலத்திற்குப் பிறகு செய்திகள் மறையும். சேமிக்கப்பட்ட நகல்களும் சேர்க்கைக்குத் தேவையான பதிவுகளும் தனியாக இருக்கலாம். ஒரு குறிப்பிட்ட பதிவு பற்றித் தெரிந்துகொள்ள உரிமையாளரைக் கேளுங்கள்."),
    ("analytics", "Analytics மற்றும் வழிகாட்டி",
     "கீழே உள்ள அமைப்பில் அனுமதித்தால் மட்டுமே Google Analytics மற்றும் Microsoft Clarity ஏற்றப்படும். Clarity பக்கங்களில் செய்யும் ஸ்க்ரோல், கிளிக் போன்ற செயல்களை (அமர்வுப் பதிவுகள் உட்பட) பதிவு செய்து இணையதளத்தை மேம்படுத்த உதவுகிறது. இணையதளம் எப்படிப் பயன்படுத்தப்படுகிறது என்பதை அறிய குக்கீகள், பார்க்கும் பக்கங்கள், செயல்கள், உலாவி மற்றும் சாதனத் தகவல்கள் பயன்படுத்தப்படும். உங்கள் விருப்பம் உலாவியில் சேமிக்கப்படும். அதை எப்போது வேண்டுமானாலும் மாற்றலாம். WhatsApp அல்லது Google Maps திறக்கும்போது அந்தந்த சேவையின் தனியுரிமைக் கொள்கை பொருந்தும்."),
    ("children", "குழந்தைகள் மற்றும் வகுப்புப் புகைப்படங்கள்",
     "குழந்தைகளின் சார்பாக பெற்றோர் அல்லது பாதுகாவலர் எங்களைத் தொடர்புகொள்ள வேண்டும். குழந்தைகளின் படங்களை வெளியிடுவதற்கு முன் பெற்றோரின் அனுமதியைப் பெறுகிறோம். புகைப்படத்தை நீக்கவோ அனுமதி பற்றிக் கேட்கவோ உரிமையாளரைத் தொடர்புகொள்ளுங்கள்."),
    ("requests", "தகவல் தொடர்பான கோரிக்கைகள்",
     "உங்களிடம் தொடர்புடைய தகவல்களைப் பார்க்க, திருத்த அல்லது நீக்கக் கோர, படத்திற்கான அனுமதியை மாற்ற அல்லது தனியுரிமை குறித்து கேட்க, உரிமையாளரை WhatsApp, தொலைபேசி அல்லது நேரில் தொடர்புகொள்ளுங்கள். சரியான பதிவைக் கண்டறிய சில விவரங்களைக் கேட்கலாம்."),
]

TERMS_TA = [
    ("trial", "அறிமுக வகுப்பு அல்லது சேர்க்கை பற்றி கேளுங்கள்",
     "WhatsApp, தொலைபேசி அல்லது எஸ்.எஸ்.எம். நகர் மையத்தில் (பார்க் 63-இல் வசிப்பவர்கள் அங்கும்) நேரில் உரிமையாளரிடம் கேளுங்கள். இரண்டு நாள் அறிமுக வகுப்பு, காலியிடங்கள், மையம், நேரம் மற்றும் வகுப்பு முறையை உரிமையாளர் விளக்குவார். இணையதளத்தில் நேரத்தைத் தேர்ந்தெடுப்பது ஒரு விசாரணையே. உரிமையாளர் உறுதி செய்த பிறகுதான் உங்களுக்கு இடம் ஒதுக்கப்படும்."),
    ("payments", "பணம் செலுத்துவதற்கு முன் கேளுங்கள்",
     "கட்டணம், அதில் உள்ள சேவைகள், வகுப்பை ரத்து செய்தல், தவறவிட்ட வகுப்பு, நேர மாற்றம் மற்றும் பணத்தைத் திரும்பப் பெறுவது குறித்து சேர்வதற்கு முன் உரிமையாளரிடம் கேளுங்கள். நீங்கள் தேர்ந்தெடுக்கும் வகுப்புக்கு என்ன பொருந்தும் என்பதை அவர் விளக்குவார்."),
    ("participation", "வகுப்பில் பங்கேற்பது",
     "மையத்தில் அல்லது ஆன்லைனில் சேர்வது பற்றிக் கேட்கலாம். ஆன்லைன் வகுப்பில் தடையில்லாத பாதுகாப்பான இடத்தில் பயிற்சி செய்யுங்கள். குழந்தையைச் சேர்ப்பதற்கு முன் பெற்றோர் அல்லது பாதுகாவலர் உரிமையாளரிடம் பேச வேண்டும். உங்களின் பயிற்சியைப் பாதிக்கக்கூடிய உடல் வரம்புகளை ஆசிரியரிடம் தனிப்பட்ட முறையில் தெரிவியுங்கள்."),
    ("health", "உடல்நலம் மற்றும் பாதுகாப்பு",
     "யோகாவில் உடல் இயக்கம் உண்டு. உங்களுக்கு ஏற்றபடி பயிற்சியை மாற்ற வேண்டியிருக்கலாம். வலியோ உடல்நலக் குறைவோ ஏற்பட்டால் நிறுத்துங்கள். பங்கேற்பது பற்றி சந்தேகம் இருந்தால் தகுதியான மருத்துவ நிபுணரிடம் கேளுங்கள். வகுப்பு வழிகாட்டுதலும் இணையதளக் கட்டுரைகளும் பொது தகவலுக்கானவை. அவை மருத்துவ ஆலோசனைக்கு மாற்றாகாது."),
]


def build_page(slug, title, sections, tamil, privacy):
    lang = "ta" if tamil else "en"
    path = "ta/" + slug if tamil else slug
    alt = slug if tamil else "ta/" + slug
    home = "/ta/index.html" if tamil else "/"
    contents = "இந்தப் பக்கத்தில்" if tamil else "On this page"
    question = ("வணக்கம் Happy Yogis! மைய உரிமையாளரிடம் ஒரு கேள்வி கேட்க விரும்புகிறேன்."
                if tamil else "Hello Happy Yogis! I have a question for the centre owner.")
    ask = "உரிமையாளரிடம் WhatsApp-ல் கேளுங்கள்" if tamil else "Ask the owner on WhatsApp"
    call = "உரிமையாளரை அழைக்கவும்" if tamil else "Call the owner"
    visit = "மையத்தில் நேரில் கேளுங்கள்" if tamil else "Ask in person at either centre"
    updated = "புதுப்பிக்கப்பட்டது" if tamil else "Last updated"
    toc = "".join(f'<li><a class="underline" href="#{key}">{label}</a></li>' for key, label, _ in sections)
    prose = "".join(f'<section id="{key}" class="mt-8"><h2 class="text-d3">{label}</h2>'
                    f'<p class="mt-3 leading-relaxed text-muted">{text}</p></section>'
                    for key, label, text in sections)
    settings = (f'<p class="mt-6 text-sm"><a href="#analytics-settings" class="underline">'
                f'{"Analytics அமைப்புகள்" if tamil else "Manage analytics in the footer"}</a></p>'
                if privacy else "")
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": title,
              "url": f"{BASE}/{path}", "inLanguage": lang}
    header = head(title=f"{title} | Happy Yogis", desc=sections[0][2].split(". ")[0] + ".",
                  path=path, schema=schema, lang=lang, alt=("en" if tamil else "ta", alt), pre_path="/")
    navigation = nav(alt_href="/" + alt, lang=lang)
    if tamil:
        ta.CURRENT[0] = path
        ta.PAGE_EN_ABS[path] = "/" + slug
        navigation = ta.nav()

    return header + f'''<body class="font-body bg-paper text-ink">
{navigation}
<main id="main" class="mx-auto max-w-3xl px-5 pb-16 pt-32 sm:px-8">
    <h1 class="text-d1">{title}</h1>
    <p class="mt-3 text-sm text-muted">{updated} <time datetime="2026-11-30">{"30 நவம்பர் 2026" if tamil else "30 November 2026"}</time></p>
    <nav class="mt-8 rounded border border-line bg-sand p-5" aria-label="{contents}">
        <p class="font-medium">{contents}</p>
        <ul class="mt-3 grid gap-2 text-sm">{toc}</ul>
    </nav>
    {prose}
    {settings}
    <div class="mt-8 flex flex-wrap gap-4 border-t border-line pt-5">
        <a href="{wa(question)}" class="underline">{ask}</a>
        <a href="{PHONE_HREF}" class="underline">{call} {PHONE_TEXT}</a>
        <a href="{home}#visit" class="underline">{visit}</a>
    </div>
</main>
{ta.footer() if tamil else footer()}
{SCRIPT}'''


if __name__ == "__main__":
    for slug, title, title_ta, en, tamil in [
        ("privacy-policy.html", "Privacy Policy", "தனியுரிமைக் கொள்கை", PRIVACY, PRIVACY_TA),
        ("terms-of-service.html", "Terms of Service", "சேவை விதிமுறைகள்", TERMS, TERMS_TA),
    ]:
        for localized, page_title, sections in [(False, title, en), (True, title_ta, tamil)]:
            path = ROOT / ("ta" if localized else "") / slug
            path.parent.mkdir(exist_ok=True)
            path.write_text(build_page(slug, page_title, sections, localized, en is PRIVACY), encoding="utf-8")
