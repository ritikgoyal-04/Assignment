
def check_eligibility(memory):
    age = memory.get("उम्र")
    income = memory.get("आय")

    if age is None or income is None:
        return "पात्रता जांच के लिए पर्याप्त जानकारी उपलब्ध नहीं है।"

    # ❌ Not eligible cases
    if age < 18 or income > 500000:
        return (
            "आपकी उम्र और आय के आधार पर, "
            "आप वर्तमान में किसी भी प्रमुख सरकारी योजना के लिए पात्र नहीं हैं।"
        )

    # ✅ Eligible cases
    schemes = []

    if income <= 200000:
        schemes.append("प्रधानमंत्री आवास योजना")
        schemes.append("आयुष्मान भारत योजना")

    if income <= 500000:
        schemes.append("उज्ज्वला योजना")

    if not schemes:
        return (
            "आपकी जानकारी के अनुसार, "
            "आप फिलहाल किसी भी सरकारी योजना के लिए पात्र नहीं हैं।"
        )

    scheme_text = " और ".join(schemes)
    return (
        f"आप {scheme_text} के लिए पात्र हैं। "
        "आवेदन आप नज़दीकी CSC केंद्र या सरकारी पोर्टल पर कर सकते हैं।"
    )