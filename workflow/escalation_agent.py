ESCALATION_KEYWORDS = {
    "complaint": [
        "terrible",
        "bad service",
        "complaint",
        "frustrated",
        "angry",
        "disappointed"
    ],

    "medical": [
        "safe during pregnancy",
        "side effects",
        "medical",
        "allergy",
        "pain",
        "infection"
    ],

    "human_request": [
        "human",
        "real person",
        "manager",
        "agent",
        "someone else"
    ],

    "pricing_negotiation": [
        "discount",
        "cheaper",
        "lower price",
        "negotiate",
        "reduce the price"
    ]
}


def detect_escalation(user_message):

    user_message = user_message.lower()

    for category, keywords in ESCALATION_KEYWORDS.items():

        for keyword in keywords:

            if keyword in user_message:
                return True, category

    return False, None
