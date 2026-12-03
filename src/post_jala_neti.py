"""Happy Yogis one-off Jala Neti workshop announcement."""

REGISTRATION = "https://docs.google.com/forms/d/e/1FAIpQLSdx6PzGD0Ewc_MQgcWvUIgmtw1iuohhzyq-mw9XlJWuEyxg2g/viewform"
SLUG = "jala-neti-shat-kriyas-workshop-perungalathur.html"

def make(para, bullets):
    register = (f'<a href="{REGISTRATION}" target="_blank" rel="noopener" '
                'class="inline-flex items-center px-5 py-3 bg-ink text-white font-medium rounded hover:bg-blue transition-colors">'
                'Register for the workshop</a>')
    return {
        "slug": SLUG,
        "date": "2026-12-03",
        "date_text": "3 December 2026",
        "title": "Jala Neti & Shat Kriyas Workshop, Perungalathur",
        "meta": "Join Happy Yogis for guided Jala Neti practice and an introduction to Shat Kriyas on 13 December 2026 in New Perungalathur. Register for Rs. 300.",
        "standfirst": ("Dear Yogis, join Happy Yogis on Sunday, 13 December 2026, for a "
                       "hands-on Jala Neti session and an introduction to traditional yogic "
                       "cleansing techniques, guided by Mr. Nirmal Kumar, M.Sc."),
        "photo": "ima5",
        "og_img": "jala-neti-workshop-poster-2026.jpg",
        "og_width": 1087,
        "og_height": 1536,
        "short": [
            "<strong>Instructor:</strong> Mr. Nirmal Kumar, M.Sc.",
            "<strong>Date:</strong> Sunday, 13 December 2026",
            "<strong>Time:</strong> 8:00 AM to 9:30 AM",
            "<strong>Venue:</strong> Mother Teresa Park, SSM Nagar, New Perungalathur, Chennai",
            "<strong>Workshop fee:</strong> &#8377;300 per participant (18+ only)",
            register,
        ],
        "body": [
            ("Explore yoga beyond asanas", para(
                "Happy Yogis Yoga Centre warmly invites you to a special morning of learning "
                "and guided practice. Jala Neti is a traditional yogic nasal cleansing technique "
                "and is part of Shat Kriyas, the six traditional yogic cleansing practices. "
                "This workshop is an opportunity to learn about this aspect of yoga in a "
                "guided setting, rather than trying the technique on your own for the first time.",
                "The photograph above shows a regular Happy Yogis class, not the upcoming workshop.")),
            ("Meet your instructor", para(
                "<strong>Mr. Nirmal Kumar, M.Sc.</strong>",
                "Yoga Professional and Therapist | Academic Facilitator | Yoga Research Scholar",
                "Mr. Nirmal Kumar will instruct the practical Jala Neti session and introduce "
                "participants to Shat Kriyas.")),
            ("What you will learn", bullets(
                "Hands-on practice of Jala Neti (nasal cleansing) under guidance.",
                "An introduction to Shat Kriyas (traditional yogic cleansing techniques).",
                "All required equipment will be provided at the venue; you do not need to bring a Jala Neti pot.")),
            ("Who can participate?", para(
                "This session is for participants aged 18 and above. As stated in the event "
                "announcement, it is not suitable for people with severe sinus issues, migraine "
                "or a history of nasal surgery. If you are unsure whether nasal cleansing is "
                "appropriate for you, consult a qualified healthcare professional before participating.",
                "This is an educational yoga workshop, not medical treatment.")),
            ("Registration and payment", para(
                "The registration fee for this special workshop is <strong>&#8377;300</strong>. "
                "Complete the registration form below. Payment can be made via UPI to "
                "<strong>99942 47450</strong>, as listed in the event announcement.",
                register,
                "For further information, contact our yoga trainers:",
                'Karthika: <a href="tel:+919994247450" class="text-blue font-medium hover:underline">99942 47450</a><br>'
                'Surekha: <a href="tel:+919025629706" class="text-blue font-medium hover:underline">90256 29706</a>',
                "We look forward to welcoming you for an enriching morning of learning and practice at "
                "Mother Teresa Park. See you on Sunday!")),
        ],
        "event": {
            "@type": "Event",
            "name": "Jala Neti Practical Session and Introduction to Shat Kriyas",
            "startDate": "2026-12-13T08:00:00+05:30",
            "endDate": "2026-12-13T09:30:00+05:30",
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "eventStatus": "https://schema.org/EventScheduled",
            "location": {
                "@type": "Place",
                "name": "Mother Teresa Park",
                "address": {"@type": "PostalAddress", "streetAddress": "SSM Nagar, New Perungalathur",
                            "addressLocality": "Chennai", "addressRegion": "Tamil Nadu", "addressCountry": "IN"}
            },
            "organizer": {"@type": "Organization", "name": "Happy Yogis Yoga Centre", "url": "https://happyyogis.in/"},
            "offers": {"@type": "Offer", "price": 300, "priceCurrency": "INR", "url": REGISTRATION},
            "description": "Guided hands-on Jala Neti practice and introduction to Shat Kriyas for adults aged 18 and above, instructed by Mr. Nirmal Kumar, M.Sc."
        },
    }
