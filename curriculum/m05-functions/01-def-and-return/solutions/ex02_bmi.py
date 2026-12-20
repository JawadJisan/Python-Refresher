"""Exercise 2 · BMI with a category"""


def bmi(weight_kg, height_m):
    value = round(weight_kg / height_m**2, 1)
    if value < 18.5:
        category = "underweight"
    elif value < 25:
        category = "normal"
    elif value < 30:
        category = "overweight"
    else:
        category = "obese"
    return value, category
