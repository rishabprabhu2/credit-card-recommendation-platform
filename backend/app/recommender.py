from app.data import CREDIT_CARDS

SPEND_CATEGORIES = ["groceries", "dining", "travel", "gas", "online_shopping", "rent"]

GOAL_WEIGHTS = {
    "maximize cash back": {"groceries": 1.2, "gas": 1.2, "online_shopping": 1.2},
    "travel rewards": {"travel": 1.5, "dining": 1.2},
    "no annual fee": {},
    "build credit": {},
    "simple rewards": {},
}

def estimate_annual_value(profile: dict, card: dict) -> float:
    monthly_value = 0
    weights = GOAL_WEIGHTS.get(profile.get("goal", ""), {})

    for category in SPEND_CATEGORIES:
        spend = profile.get(category, 0)
        rate = card["reward_rates"].get(category, 1)
        weight = weights.get(category, 1)
        monthly_value += spend * (rate / 100) * weight

    annual_rewards = monthly_value * 12
    first_year_bonus = card.get("bonus_value", 0) * 0.35
    return round(annual_rewards + first_year_bonus - card["annual_fee"], 2)


def explain(profile: dict, card: dict, value: float):
    reasons = []
    top_spend = sorted(SPEND_CATEGORIES, key=lambda c: profile.get(c, 0), reverse=True)[:2]

    for category in top_spend:
        rate = card["reward_rates"].get(category, 1)
        if rate >= 3:
            reasons.append(f"Strong {rate}x rewards match your high {category.replace('_', ' ')} spending")

    if profile.get("goal") in card.get("best_for", []):
        reasons.append(f"Matches your financial goal: {profile.get('goal')}")

    if card["annual_fee"] == 0:
        reasons.append("No annual fee improves long-term value")
    elif value > 400:
        reasons.append("Estimated rewards outweigh the annual fee")

    if profile.get("travel_frequency", 0) >= 5 and "travel" in card.get("best_for", []):
        reasons.append("Good fit for frequent travel")

    if not reasons:
        reasons.append("Balanced rewards profile fits your spending pattern")

    return reasons[:3]


def recommend_cards(profile: dict):
    recommendations = []

    for card in CREDIT_CARDS:
        if profile["credit_score"] < card["min_credit_score"]:
            continue

        value = estimate_annual_value(profile, card)
        score = value

        if profile["goal"] == "no annual fee" and card["annual_fee"] == 0:
            score += 150
        if profile["goal"] == "travel rewards" and "travel" in card["best_for"]:
            score += 125
        if profile["goal"] == "simple rewards" and "simple rewards" in card["best_for"]:
            score += 100
        if profile["goal"] == "build credit" and card["annual_fee"] == 0:
            score += 75

        recommendations.append({
            "card_name": card["card_name"],
            "issuer": card["issuer"],
            "score": round(score, 2),
            "estimated_annual_value": value,
            "reasons": explain(profile, card, value),
        })

    return sorted(recommendations, key=lambda x: x["score"], reverse=True)[:3]
