"""Chat helper (yas, 17 Dec 2026): replaces the floating WhatsApp button.

yas: "Change the WhatsApp floating chat into something better. Like it should
chat with the visitor and help them choose the perfect plan, if they are not
sure get their gmail or mobile number, so that we can reach back." yas chose a
tap-to-pick helper, with numbers and emails going to a Google Sheet in the
centre's own Google account (happyyogis01@gmail.com) through an Apps Script
web app that yas deployed.

Without JavaScript the button is still the plain WhatsApp link. With it,
site-interactions.js turns the button into a small chat panel built from the
words below. Prices come from plans.PRICES so the helper and the plans
section cannot disagree; only prices and facts the owner gave are used.
"""
import json
from html import escape

from build import icon, wa

# Apps Script web app in the centre's account. It appends one row per
# enquiry to the "Happy Yogis enquiries" sheet and emails the centre.
CHAT_ENDPOINT = ("https://script.google.com/macros/s/AKfycbyhp_6RJBN65mGeNdfNcHLqyUj5"
                 "BSQYWKn6aa5jK2VnYRYnBMkw0EfL_H8p3OnDtUt6/exec")


def _words(tamil):
    from plans import PRICES as P, ABROAD as A  # plans imports build, so import late
    t = (lambda ta, en: ta) if tamil else (lambda ta, en: en)
    week = t("வாரத்தில் 5 நாள், திங்கள் முதல் வெள்ளி.", "Classes run 5 days a week, Monday to Friday.")
    return dict(
        title="Happy Yogis",
        sub=t("உங்களுக்கான திட்டத்தைக் கண்டறியுங்கள்", "Find the right plan"),
        close=t("மூடு", "Close"),
        hello=t("வணக்கம்! சரியான திட்டத்தைத் தேர்வு செய்ய உதவுகிறேன். எதைத் தேடுகிறீர்கள்?",
                "Hi! I can help you pick a plan. What are you looking for?"),
        oGroup=t("குழு வகுப்புகள்", "Group classes"),
        oSolo=t("ஒருவருக்கு ஒருவர், ஆன்லைன்", "One-on-one, online"),
        oAbroad=t("இந்தியாவுக்கு வெளியே இருக்கிறேன்", "I live outside India"),
        oUnsure=t("இன்னும் தெரியவில்லை", "Not sure yet"),
        oAsk=t("ஒரு கேள்வி கேட்க வேண்டும்", "I have a question"),
        where=t("எங்கே சேர விரும்புகிறீர்கள்?", "Where would you like to join?"),
        cSsm=t("எஸ்.எஸ்.எம். நகர்", "SSM Nagar"),
        cPark=t("பார்க் 63 (குடியிருப்போர் மட்டும்)", "Park 63 (residents only)"),
        cOnline=t("ஆன்லைன்", "Online"),
        count=t("உங்கள் வீட்டிலிருந்து எத்தனை பேர்?", "How many from your home?"),
        n1=t("நான் மட்டும்", "Just me"),
        n2=t("நாங்கள் 2 பேர்", "2 of us"),
        n3=t("நாங்கள் 3 பேர்", "3 of us"),
        r1=t(f"மாதம் ₹{P['g1']}. ", f"That's ₹{P['g1']} a month. ") + week,
        r2=t(f"இருவருக்கும் சேர்த்து மாதம் ₹{P['g2']}, ₹{P['save2']} சேமிப்பு. ",
             f"That's ₹{P['g2']} a month for both of you, so you save ₹{P['save2']}. ") + week,
        r3=t(f"மூவருக்கும் சேர்த்து மாதம் ₹{P['g3']}, ₹{P['save3']} சேமிப்பு. ",
             f"That's ₹{P['g3']} a month for all three of you, so you save ₹{P['save3']}. ") + week,
        onlineNote=t("ஆன்லைனில் சேர்ந்தால் எஸ்.எஸ்.எம். நகருக்கு நேரிலும் வரலாம்.",
                     "Joining online? You can come to SSM Nagar in person too."),
        days=t("வாரத்தில் எத்தனை நாள்?", "How many days a week?"),
        d3=t("வாரத்தில் 3 நாள்", "3 days a week"),
        d5=t("வாரத்தில் 5 நாள்", "5 days a week"),
        rd3=t(f"வாரத்தில் 3 நாளுக்கு மாதம் ₹{P['o3']}. ஒவ்வொரு வகுப்பும் 50 நிமிடம், ஆன்லைனில், உங்களுக்கு வசதியான நேரத்தில்.",
              f"That's ₹{P['o3']} a month for 3 days a week. Each class is 50 minutes, online, at a time that suits you."),
        rd5=t(f"வாரத்தில் 5 நாளுக்கு மாதம் ₹{P['o5']}. ஒவ்வொரு வகுப்பும் 50 நிமிடம், ஆன்லைனில், உங்களுக்கு வசதியான நேரத்தில்.",
              f"That's ₹{P['o5']} a month for 5 days a week. Each class is 50 minutes, online, at a time that suits you."),
        india=t("இந்தக் கட்டணங்கள் இந்தியாவில் உள்ளவர்களுக்கு.", "These prices are for students in India."),
        # Students who live outside India (plans.ABROAD): one-on-one only, USD.
        abIntro=t("இந்தியாவுக்கு வெளியே இருப்பவர்களுக்கு ஒருவருக்கு ஒருவர் ஆன்லைன் வகுப்புகள், உங்கள் நேரத்துக்கு ஏற்ப. "
                  "கட்டணம் அமெரிக்க டாலரில். எதைத் தேர்வு செய்கிறீர்கள்?",
                  "For students outside India, classes are one-on-one and online, at times set around you. "
                  "Prices are in US dollars. Which would you like?"),
        abT=t(f"அறிமுகத் தொகுப்பு, 2 வகுப்புகள் · ${A['trial']}", f"Trial pack, 2 classes · ${A['trial']}"),
        ab3=t(f"வாரத்தில் 3 நாள் · மாதம் ${A['o3']}", f"3 days a week · ${A['o3']} a month"),
        ab5=t(f"வாரத்தில் 5 நாள் · மாதம் ${A['o5']}", f"5 days a week · ${A['o5']} a month"),
        rabT=t(f"அறிமுகத் தொகுப்பு: 2 ஒருவருக்கு ஒருவர் வகுப்புகள், ${A['trial']}. ஒருவருக்கு ஒரு முறை மட்டும்.",
               f"The trial pack is 2 one-on-one classes for ${A['trial']}. It's one per student."),
        rab3=t(f"வாரத்தில் 3 நாளுக்கு மாதம் ${A['o3']}, ஒருவருக்கு ஒருவர், ஆன்லைனில்.",
               f"That's ${A['o3']} a month for 3 days a week, one-on-one and online."),
        rab5=t(f"வாரத்தில் 5 நாளுக்கு மாதம் ${A['o5']}, ஒருவருக்கு ஒருவர், ஆன்லைனில்.",
               f"That's ${A['o5']} a month for 5 days a week, one-on-one and online."),
        pabT=t("அறிமுகத் தொகுப்பு, 2 வகுப்புகள்", "Trial pack, 2 classes"),
        pab3=t("வாரத்தில் 3 நாள்", "3 days a week"), pab5=t("வாரத்தில் 5 நாள்", "5 days a week"),
        priceAbT=f"${A['trial']}", priceAb3=f"${A['o3']}", priceAb5=f"${A['o5']}",
        pAbroad=t("இந்தியாவுக்கு வெளியே, ஒருவருக்கு ஒருவர் ஆன்லைன்", "Outside India, one-on-one online"),
        waAbroad=t("வணக்கம் Happy Yogis! நான் இந்தியாவுக்கு வெளியே இருக்கிறேன். ஒருவருக்கு ஒருவர் ஆன்லைன் வகுப்புகள் பற்றி அறிய விரும்புகிறேன்.",
                   "Hello Happy Yogis! I live outside India and I'd like to ask about one-on-one online classes."),
        wCountry=t("நாடு", "Country"),
        fCountry=t("உங்கள் நாடு", "Your country"),
        eCountry=t("உங்கள் நாட்டைச் சேர்க்கவும்.", "Please add your country."),
        next=t("அடுத்து என்ன செய்யலாம்?", "What would you like to do next?"),
        aWa=t("WhatsApp-ல் அனுப்பு", "Send on WhatsApp"),
        aCall=t("என்னைத் தொடர்புகொள்ளுங்கள்", "Ask them to call me"),
        aRestart=t("மீண்டும் தொடங்கு", "Start over"),
        unsure=t("பரவாயில்லை. உங்கள் தொலைபேசி எண் அல்லது மின்னஞ்சலைக் கொடுங்கள். சரியான திட்டத்தைத் தேர்வு செய்ய மையம் உதவும்.",
                 "No problem. Leave your number or email and the centre will help you choose."),
        callIntro=t("உங்கள் தொலைபேசி எண் அல்லது மின்னஞ்சலைக் கொடுங்கள். மையம் உங்களைத் தொடர்புகொள்ளும்.",
                    "Leave your number or email and the centre will get in touch."),
        fName=t("உங்கள் பெயர் (விருப்பம்)", "Your name (optional)"),
        # One box for phone or email, so the call-back form is quick (yas, 18 Dec).
        fContact=t("தொலைபேசி எண் அல்லது மின்னஞ்சல்", "Phone number or email"),
        fContactAbroad=t("தொலைபேசி (நாட்டுக் குறியீட்டுடன்) அல்லது மின்னஞ்சல்",
                         "Phone (with country code) or email"),
        back=t("← பின் செல்ல", "← Back"),
        limit=t("உங்கள் விவரங்கள் ஏற்கனவே எங்களுக்கு வந்துவிட்டன. மையம் விரைவில் தொடர்புகொள்ளும். அவசரம் என்றால் WhatsApp-ல் செய்தி அனுப்பலாம்.",
                "We already have your details, and the centre will get back to you soon. "
                "If it's urgent, you can message us on WhatsApp."),
        fSend=t("அனுப்பு", "Send"),
        fPrivacy=t("உங்களைத் தொடர்புகொள்ள மட்டுமே இதைப் பயன்படுத்துவோம்.",
                   "We only use this to get back to you about classes."),
        privacyLink=t("தனியுரிமைக் கொள்கை", "Privacy policy"),
        privacyHref="/ta/privacy-policy.html" if tamil else "/privacy-policy.html",
        eNone=t("தொலைபேசி எண் அல்லது மின்னஞ்சலைச் சேர்க்கவும்.", "Please add a phone number or an email."),
        ePhone=t("தொலைபேசி எண் சரியாகத் தெரியவில்லை.", "That phone number doesn't look right."),
        eEmail=t("மின்னஞ்சல் சரியாகத் தெரியவில்லை.", "That email doesn't look right."),
        sending=t("அனுப்புகிறது…", "Sending…"),
        done=t("நன்றி! மையம் விரைவில் உங்களைத் தொடர்புகொள்ளும்.", "Thanks! The centre will get back to you soon."),
        fail=t("அனுப்ப முடியவில்லை. WhatsApp-ல் எங்களுக்குச் செய்தி அனுப்பலாம்.",
               "That didn't go through. You can message us on WhatsApp instead."),
        waGroup=t("வணக்கம் Happy Yogis! குழு வகுப்பு பற்றி அறிய விரும்புகிறேன்.",
                  "Hello Happy Yogis! I'm interested in group classes."),
        waSolo=t("வணக்கம் Happy Yogis! ஒருவருக்கு ஒருவர் ஆன்லைன் வகுப்பு பற்றி அறிய விரும்புகிறேன்.",
                 "Hello Happy Yogis! I'd like to ask about one-on-one online classes."),
        waAsk=t("வணக்கம் Happy Yogis! உங்கள் யோகா வகுப்புகள் பற்றி ஒரு கேள்வி.",
                "Hello Happy Yogis! I have a question about your yoga classes."),
        wCentre=t("மையம்", "Centre"),
        wPlan=t("திட்டம்", "Plan"),
        wClasses=t("வகுப்புகள்", "Classes"),
        wMonth=t("மாதம்", "a month"),
        pGroup=t("குழு வகுப்பு", "Group class"),
        pSolo=t("ஒருவருக்கு ஒருவர், ஆன்லைன்", "One-on-one, online"),
        pUnsure=t("இன்னும் முடிவு செய்யவில்லை", "Not sure yet"),
        g1=t("1 நபர்", "1 person"), g2=t("ஒரே வீட்டிலிருந்து 2 பேர்", "2 from the same home"),
        g3=t("ஒரே வீட்டிலிருந்து 3 பேர்", "3 from the same home"),
        price1=f"₹{P['g1']}", price2=f"₹{P['g2']}", price3=f"₹{P['g3']}",
        priceD3=f"₹{P['o3']}", priceD5=f"₹{P['o5']}",
    )


def chat_helper(tamil=False):
    """The floating button. The words ride along as JSON for the script."""
    label = "உதவி" if tamil else "Chat"
    aria = ("Happy Yogis-உடன் பேசுங்கள்" if tamil else "Chat with Happy Yogis")
    hello = ("வணக்கம் Happy Yogis! உங்கள் யோகா வகுப்புகள் பற்றி அறிய விரும்புகிறேன்." if tamil
             else "Hello Happy Yogis! I would like to know more about your yoga classes.")
    words = escape(json.dumps(_words(tamil), ensure_ascii=False), quote=True)
    return f"""    <aside aria-label="{"விரைவுத் தொடர்பு" if tamil else "Quick contact"}" class="quick-contact" data-chat
           data-endpoint="{CHAT_ENDPOINT}" data-words="{words}">
        <a href="{wa(hello)}" target="_blank" rel="noopener" data-chat-open
           class="fixed bottom-5 right-5 z-40 inline-flex items-center gap-2 pl-3.5 pr-4 py-3 rounded-full bg-[#17843F] text-white text-sm font-medium hover:bg-[#126B33] transition-colors"
           aria-label="{aria}">
            {icon('message-circle', 'w-5 h-5')}<span class="hidden sm:inline">{label}</span>
        </a>
    </aside>
"""
