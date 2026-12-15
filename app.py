def review_change(order, remaining_budget):
    cost = order["cost"]
    if cost < 0 or remaining_budget < 0:
        raise ValueError("Costs must be nonnegative")
    if cost > remaining_budget:
        return "budget_escalation"
    return "approved" if order.get("approved") else "pending_approval"


if __name__ == "__main__":
    print(review_change({"cost": 1200}, 5000))
