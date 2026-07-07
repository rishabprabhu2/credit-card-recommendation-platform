from app.data import PROFILES, FEEDBACK, profiles_df
from app.recommender import recommend_cards


def calculate_kpis():
    df = profiles_df()
    recommendations = [recommend_cards(profile)[0] for profile in PROFILES if recommend_cards(profile)]

    avg_value = sum(r["estimated_annual_value"] for r in recommendations) / len(recommendations)
    feedback_count = len(FEEDBACK)
    positive_feedback = [f for f in FEEDBACK if f["rating"] >= 4]
    clicked_apply = [f for f in FEEDBACK if f["clicked_apply"]]
    accurate = [f for f in FEEDBACK if f["selected_card"] == f["recommended_card"]]

    return {
        "total_profiles_analyzed": len(PROFILES),
        "total_recommendations_generated": len(recommendations),
        "average_estimated_annual_value": round(avg_value, 2),
        "average_credit_score": round(df["credit_score"].mean(), 1),
        "average_monthly_spend": round(df[["groceries", "dining", "travel", "gas", "online_shopping", "rent"]].sum(axis=1).mean(), 2),
        "travel_rewards_goal_share": round((df["goal"].eq("travel rewards").mean()) * 100, 2),
        "no_annual_fee_goal_share": round((df["goal"].eq("no annual fee").mean()) * 100, 2),
        "feedback_submissions": feedback_count,
        "recommendation_accuracy": round((len(accurate) / feedback_count) * 100, 2) if feedback_count else 0,
        "average_feedback_rating": round(sum(f["rating"] for f in FEEDBACK) / feedback_count, 2) if feedback_count else 0,
        "apply_click_rate": round((len(clicked_apply) / feedback_count) * 100, 2) if feedback_count else 0,
        "positive_feedback_rate": round((len(positive_feedback) / feedback_count) * 100, 2) if feedback_count else 0,
        "feature_adoption_rate": round((feedback_count / len(PROFILES)) * 100, 2),
    }
