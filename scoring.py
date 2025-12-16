


def calculate_score(row):
    score = 0

    # -------------------------------
    # 1. Role Fit (High Weight)
    # -------------------------------
    role_keywords = [
        "toxicology",
        "safety",
        "preclinical",
        "hepatic",
        "3d"
    ]

    title = row["title"].lower()
    if any(keyword in title for keyword in role_keywords):
        score += 30

    # -------------------------------
    # 2. Company Intent (Funding)
    # -------------------------------
    high_intent_funding = ["series a", "series b", "series c", "ipo"]

    if row["funding_stage"].lower() in high_intent_funding:
        score += 20

    # -------------------------------
    # 3. Technographic Fit
    # -------------------------------
    if row["uses_invitro"].lower() == "yes":
        score += 15

    # -------------------------------
    # 4. Scientific Intent (Very High)
    # -------------------------------
    recent_publication_threshold = 2023

    if (
        "liver" in row["publication_topic"].lower()
        and row["publication_year"] >= recent_publication_threshold
    ):
        score += 40

    # -------------------------------
    # Final Normalization
    # -------------------------------
    return min(score, 100)
