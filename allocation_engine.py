import json

with open("city_data.json") as f:
    CITY_DATA = json.load(f)

def calculate_allocation(salary, city, living_situation, emi, goals):
    city_info = CITY_DATA.get(city, CITY_DATA["Chennai"])

    if living_situation == "With family":
        rent = 0
    elif living_situation == "PG / shared room":
        rent = city_info["avg_rent_1bhk"] * 0.5
    else:
        rent = city_info["avg_rent_1bhk"]

    transport = city_info["transport"]
    groceries = city_info["groceries"]
    fixed_expenses = rent + transport + groceries + emi

    remaining = salary - fixed_expenses

    if remaining <= 0:
        return None, "Your fixed expenses exceed your salary. Consider shared accommodation or a lower-cost city."

    if city_info["tier"] == 1:
        invest_pct = 0.12 if salary < 40000 else 0.18
    else:
        invest_pct = 0.15 if salary < 40000 else 0.22

    goal_boost = 0.05 if goals else 0
    invest_amount = round(remaining * (invest_pct + goal_boost))
    discretionary = remaining - invest_amount
    emergency_fund_months = round(fixed_expenses * 3)

    return {
        "salary": salary,
        "city": city,
        "rent": round(rent),
        "transport": transport,
        "groceries": groceries,
        "emi": emi,
        "investments": invest_amount,
        "discretionary": round(discretionary),
        "fixed_expenses": round(fixed_expenses),
        "emergency_fund_target": emergency_fund_months
    }, None

def months_to_goal(target_amount, monthly_savings, annual_return=0.08):
    if monthly_savings <= 0:
        return None
    monthly_return = annual_return / 12
    months = 0
    accumulated = 0
    while accumulated < target_amount and months < 360:
        accumulated = accumulated * (1 + monthly_return) + monthly_savings
        months += 1
    return months