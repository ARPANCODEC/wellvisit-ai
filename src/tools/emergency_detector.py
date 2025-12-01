# src/tools/emergency_detector.py

EMERGENCY_KEYWORDS = [
    "severe chest pain", "difficulty breathing", "shortness of breath",
    "unconscious", "loss of consciousness", "stroke", "heart attack",
    "seizure", "cannot breathe", "severe bleeding"
]

def is_emergency(text: str) -> bool:
    if not text:
        return False
    t = text.lower()
    return any(kw in t for kw in EMERGENCY_KEYWORDS)
