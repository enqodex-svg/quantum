"""Phase 4 content: retrieval tutor prompts and local-profile copy."""

TUTOR_SUGGESTIONS = [
    "What is quantum superposition?",
    "Explain entanglement for a beginner",
    "What is a qubit?",
    "Which experiments test Bell's theorem?",
    "How does decoherence affect a qubit?",
    "What did the 1982 Aspect experiment show?",
]

PROFILE_LEVELS = [
    "Foundational",
    "Intermediate",
    "Advanced",
]

PHASE4_FEATURES = [
    ("Retrieval tutor", "Ask a question and get cited excerpts from lessons, encyclopedia entries, scientists, simulations, quizzes, and approved research. No LLM endpoint is required."),
    ("Local profiles", "Create a browser-only profile with a display name and level. There is no server login, password, or cross-device sync."),
    ("Personal dashboard", "Track completed lessons, quiz and assessment attempts, bookmarks, recommendations, and export/import backups."),
    ("Automated research links", "Approved pipeline items are matched to lesson topics and surfaced as research updates without editing lesson prose by hand."),
]

TUTOR_DISCLAIMER = (
    "This is a retrieval prototype. It returns excerpts from the site's indexed content and links to the source. "
    "It does not invent answers, and it is not a substitute for a teacher, a textbook, or experimental advice."
)