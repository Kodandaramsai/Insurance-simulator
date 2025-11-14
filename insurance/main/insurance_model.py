def calculate_premium(age, bmi, smoker, children, gender):
    base_cost = 200
    cost = base_cost + (age * 3) + (bmi * 2)
    if smoker:
        cost += 250
    cost += children * 30
    if gender == 'male':
        cost += 50
    return round(cost, 2)
