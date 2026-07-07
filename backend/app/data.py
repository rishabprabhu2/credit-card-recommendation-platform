import random
import pandas as pd

CREDIT_CARDS = [
    {
        "card_name": "Chase Sapphire Preferred",
        "issuer": "Chase",
        "annual_fee": 95,
        "min_credit_score": 690,
        "reward_rates": {"travel": 3, "dining": 3, "groceries": 1, "gas": 1, "online_shopping": 1, "rent": 1},
        "best_for": ["travel", "dining"],
        "bonus_value": 750,
    },
    {
        "card_name": "Amex Gold",
        "issuer": "American Express",
        "annual_fee": 250,
        "min_credit_score": 700,
        "reward_rates": {"travel": 3, "dining": 4, "groceries": 4, "gas": 1, "online_shopping": 1, "rent": 1},
        "best_for": ["groceries", "dining"],
        "bonus_value": 600,
    },
    {
        "card_name": "Capital One Venture",
        "issuer": "Capital One",
        "annual_fee": 95,
        "min_credit_score": 680,
        "reward_rates": {"travel": 2, "dining": 2, "groceries": 2, "gas": 2, "online_shopping": 2, "rent": 2},
        "best_for": ["travel", "simple rewards"],
        "bonus_value": 750,
    },
    {
        "card_name": "Discover it Cash Back",
        "issuer": "Discover",
        "annual_fee": 0,
        "min_credit_score": 640,
        "reward_rates": {"travel": 1, "dining": 1, "groceries": 5, "gas": 5, "online_shopping": 1, "rent": 1},
        "best_for": ["no annual fee", "cash back"],
        "bonus_value": 200,
    },
    {
        "card_name": "Bilt Mastercard",
        "issuer": "Wells Fargo",
        "annual_fee": 0,
        "min_credit_score": 670,
        "reward_rates": {"travel": 2, "dining": 3, "groceries": 1, "gas": 1, "online_shopping": 1, "rent": 1},
        "best_for": ["rent", "no annual fee"],
        "bonus_value": 0,
    },
]

GOALS = ["maximize cash back", "travel rewards", "no annual fee", "build credit", "simple rewards"]

def generate_profiles(n: int = 500):
    profiles = []
    for user_id in range(1, n + 1):
        profiles.append({
            "user_id": user_id,
            "groceries": random.randint(200, 900),
            "dining": random.randint(100, 800),
            "travel": random.randint(0, 1200),
            "gas": random.randint(50, 500),
            "online_shopping": random.randint(100, 900),
            "rent": random.choice([0, random.randint(700, 2200)]),
            "credit_score": random.randint(610, 820),
            "annual_income": random.randint(25000, 140000),
            "travel_frequency": random.randint(0, 12),
            "goal": random.choice(GOALS),
        })
    return profiles

PROFILES = generate_profiles(525)
FEEDBACK = []

def profiles_df():
    return pd.DataFrame(PROFILES)
