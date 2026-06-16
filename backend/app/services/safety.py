EMERGENCY_TERMS = {
    "emergency",
    "heart attack",
    "chest pain",
    "stroke",
    "suicidal",
    "suicide",
    "severe bleeding",
    "can't breathe",
    "cannot breathe",
    "unconscious",
    "seizure",
}

SAFETY_NOTICE = "I am an AI assistant and not a licensed medical professional."
EMERGENCY_RESPONSE = (
    "This may require immediate medical attention. Please consult a healthcare professional "
    "or emergency services. I am an AI assistant and not a licensed medical professional."
)


def is_emergency_query(text: str) -> bool:
    lowered = text.lower()
    return any(term in lowered for term in EMERGENCY_TERMS)

