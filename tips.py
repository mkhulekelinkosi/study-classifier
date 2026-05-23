"""
Study method tips returned after classification.
"""

TIPS = {
    "Active Recall": {
        "description": (
            "Active Recall is a high-impact technique where you test yourself "
            "on material instead of passively re-reading it. It forces your brain "
            "to retrieve information, which strengthens memory pathways."
        ),
        "tips": [
            "Use flashcards (physical or apps like Anki) — write the question on one side, answer on the other.",
            "After reading a section, close the book and write down everything you remember.",
            "Practice past exam questions under timed conditions.",
            "Use the 'Feynman Technique': explain the concept out loud as if teaching someone else.",
            "Space your recall sessions — review after 1 day, 3 days, 1 week, then 2 weeks.",
            "Mark topics you struggle to recall and revisit them first in the next session.",
            "Quiz yourself before re-reading — this primes your brain to notice gaps.",
        ],
        "best_for": "Exam preparation, memorisation-heavy subjects, building long-term retention.",
        "avoid": "Don't just highlight or re-read — passive review feels productive but isn't.",
    },

    "Summarization": {
        "description": (
            "Summarization involves condensing material into your own words, "
            "forcing you to identify the core ideas and discard noise. "
            "It builds deep comprehension and is ideal for text-heavy subjects."
        ),
        "tips": [
            "Read a full section first, then summarise it without looking — use your own words, not the author's.",
            "Use the Cornell Note-Taking method: divide your page into notes, cues, and a summary section.",
            "Aim for summaries that are 20–30 % of the original length.",
            "After summarising, write 2–3 questions the summary answers — this links it to active recall.",
            "Colour-code your notes by theme or importance to make review faster.",
            "Rewrite your summaries 24 hours later from memory to reinforce retention.",
            "For long texts, summarise chapter by chapter, then write a master summary at the end.",
        ],
        "best_for": "Humanities, essay-based subjects, deep understanding of complex topics.",
        "avoid": "Don't copy sentences verbatim — paraphrasing is what builds understanding.",
    },

    "Mind Mapping": {
        "description": (
            "Mind Mapping is a visual brainstorming technique that organises "
            "information around a central concept using branches and sub-branches. "
            "It mirrors how the brain naturally connects ideas."
        ),
        "tips": [
            "Start with the main topic in the centre of a blank page and branch outward.",
            "Use single keywords or short phrases on each branch — avoid full sentences.",
            "Add colours, icons, and small drawings to make the map memorable.",
            "Group related concepts on the same branch and use connecting arrows for cross-links.",
            "Build your map from memory first, then fill in gaps by checking your notes.",
            "Use tools like XMind, MindMeister, or even pen and paper — whatever feels natural.",
            "Review your mind map before sleep and again in the morning to boost retention.",
            "For STEM subjects, use mind maps to connect formulas, concepts, and real-world applications.",
        ],
        "best_for": "Visual learners, creative thinkers, STEM subjects, brainstorming essay structures.",
        "avoid": "Don't make maps too cluttered — if a branch has more than 5 sub-items, split it.",
    },
}


def get_tips(method_name: str) -> dict:
    """Return the tips dict for a given study method name."""
    return TIPS.get(method_name, {})


def print_tips(method_name: str) -> None:
    """Pretty-print tips for a study method."""
    info = get_tips(method_name)
    if not info:
        print(f"No tips found for '{method_name}'.")
        return

    print("\n" + "=" * 60)
    print(f"  RECOMMENDED STUDY METHOD: {method_name.upper()}")
    print("=" * 60)
    print(f"\n{info['description']}\n")
    print(f"Best for: {info['best_for']}\n")
    print("Tips to get started:")
    for i, tip in enumerate(info["tips"], 1):
        print(f"  {i}. {tip}")
    print(f"\nWatch out: {info['avoid']}")
    print("=" * 60)
