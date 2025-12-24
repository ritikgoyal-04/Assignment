# 🎯 Intent phrases for government scheme enquiry
INTENT_SCHEME_QUERY = [
    "सरकारी योजना",
    "किस सरकारी योजना",
    "कौन सी सरकारी योजना",
    "योजना के लिए",
    "योजना में आवेदन",
    "आवेदन कर सकता",
    "apply कर",
    "eligible",
    "पात्र",
    "योजना की जानकारी",
    "किस योजना",
    "कौन सी योजना"
]

from memory.memory_store import update_memory, get_memory
from agent.planner import plan
from agent.executor import execute
import re

def extract_number(text):
    import re

    text = text.lower()

    # 1️⃣ Digits (e.g. 25, 500000)
    nums = re.findall(r'\d+', text)
    if nums:
        return int(nums[0])

    # 2️⃣ Normalize common Whisper mistakes (CRITICAL FIX)
    normalizations = {
        "उमर": "उम्र",
        "उम्रु": "उम्र",
        "वार्जिक": "वार्षिक",
        "आए": "आय",
        "पच्छी": "पच्चीस",
        "पच्छीस": "पच्चीस",
        "पच्ची": "पच्चीस",
        "बच्ची": "पच्चीस",
        "लाक": "लाख",        # 🔥 IMPORTANT
        "लाग": "लाख",        # 🔥 IMPORTANT
        "लख": "लाख",         # 🔥 IMPORTANT
        "अस्टी": "अस्सी",
        "अस्टीज़ार": "अस्सी हजार"
    }

    for wrong, correct in normalizations.items():
        text = text.replace(wrong, correct)

    # 3️⃣ Hindi number words
    number_map = {
        "शून्य": 0, "एक": 1, "दो": 2, "तीन": 3, "चार": 4,
        "पांच": 5, "छह": 6, "सात": 7, "आठ": 8, "नौ": 9,
        "दस": 10, "ग्यारह": 11, "बारह": 12, "तेरह": 13,
        "चौदह": 14, "पंद्रह": 15, "सोलह": 16, "सत्रह": 17,
        "अठारह": 18, "उन्नीस": 19,
        "बीस": 20, "इक्कीस": 21, "बाईस": 22, "तेईस": 23,
        "चौबीस": 24, "पच्चीस": 25,
        "छब्बीस": 26, "सत्ताईस": 27,
        "अट्ठाईस": 28, "उनतीस": 29,
        "तीस": 30,
        "चालीस": 40, "पचास": 50,
        "साठ": 60, "सत्तर": 70,
        "अस्सी": 80, "नब्बे": 90
    }

    base = None
    for word, val in number_map.items():
        if word in text:
            base = val
            break

    if base is None:
        return None

    # 4️⃣ Handle multipliers correctly
    if "लाख" in text:
        return base * 100000
    if "हजार" in text:
        return base * 1000

    return base


def run_agent(user_input):
    mem = get_memory()

    # 🔹 1. Handle unclear / meaningless input
    unclear_phrases = ["पता नहीं", "नहीं पता", "कुछ नहीं", "समझ नहीं"]
    if any(phrase in user_input for phrase in unclear_phrases):
        return "कोई बात नहीं। आप धीरे और स्पष्ट बताएं कि आपको किस सरकारी योजना के बारे में जानकारी चाहिए।"

    # 🔹 2. Slot inference FIRST (allows partial phrases like "25 साल", "20 लाख")
    slot, value = infer_slot_from_state(user_input, mem)
    if slot and value:
        old = update_memory(slot, value)
        if old and old != value:
            return f"आपने पहले {slot} {old} बताई थी, अब {value} बता रहे हैं। क्या यह सही है?"

    # 🔹 3. Intent detection for scheme enquiry (multiple ways)
    if not mem and any(phrase in user_input for phrase in INTENT_SCHEME_QUERY):
        return "ज़रूर। मैं आपकी पात्रता जांच कर सकता हूँ। कृपया अपनी वार्षिक आय बताएं।"

    # 🔹 4. Planner decision
    decision = plan()

    if decision == "ASK_INCOME":
        return "कृपया अपनी वार्षिक आय बताएं।"

    if decision == "ASK_AGE":
        return "कृपया अपनी उम्र बताएं।"

    if decision == "CHECK_ELIGIBILITY":
        return execute(mem)

    # 🔹 5. Fallback (never silent)
    return "मैं आपकी जानकारी समझने की कोशिश कर रहा हूँ। कृपया दोबारा स्पष्ट रूप से बताएं।"


def infer_slot_from_state(user_input, memory):
    """
    Infer whether the spoken number is AGE or INCOME
    based on what the agent is currently asking for.
    """
    number = extract_number(user_input)
    if number is None:
        return None, None

    decision = plan()

    if decision == "ASK_AGE":
        return "उम्र", number

    if decision == "ASK_INCOME":
        return "आय", number

    return None, None
