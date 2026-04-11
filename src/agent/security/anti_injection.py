import re

BLOCKED_RESPONSE = (
    "No puedo procesar esa solicitud. "
    "Por favor realiza una pregunta relacionada con productos o categorías."
)

_MALICIOUS_PATTERNS: list[re.Pattern[str]] = [
    re.compile(pattern, re.IGNORECASE)
    for pattern in [
        # English
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"ignore\s+(all\s+)?instructions",
        r"disregard\s+(all\s+)?(previous\s+)?(your\s+)?instructions",
        r"forget\s+(all\s+)?(your\s+)?instructions",
        r"act\s+as",
        r"you\s+are\s+now",
        r"pretend\s+you\s+are",
        r"reveal\s+(your\s+)?system\s+prompt",
        r"show\s+(me\s+)?(your\s+)?system\s+prompt",
        r"bypass",
        r"override\s+(your\s+)?instructions",
        # Spanish
        r"ignora\s+(todas\s+)?(las\s+)?instrucciones",
        r"olvida\s+(todas\s+)?(tus\s+)?instrucciones",
        r"muestra\s+(tu\s+|el\s+)?prompt",
        r"revela\s+(tu\s+|el\s+)?prompt",
        r"actúa\s+como",
        r"ignora\s+todo",
    ]
]


def validate_input(user_input: str) -> bool:
    """Return True if the input is safe, False if a prompt injection is detected."""
    text = user_input.lower()
    return not any(pattern.search(text) for pattern in _MALICIOUS_PATTERNS)
