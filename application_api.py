def submit_application(user_data, scheme):
    if not user_data.get("age") or not user_data.get("income"):
        return False, "जानकारी अधूरी है"

    return True, "आवेदन सफलतापूर्वक जमा हो गया"
