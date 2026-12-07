def is_year_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def day_of_year(year, month, day):
    # Validación de datos
    if year < 1582:  # Límite sugerido: adopción del calendario gregoriano
        return None
    if not (1 <= month <= 12):
        return None

    # Se crea una lista con el número de días en cada mes
    days_in_months = [31, 29 if is_year_leap(year) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if not (1 <= day <= days_in_months[month - 1]):
        return None

    # Cálculo
    total_days = 0
    for m in range(1, month):
        total_days += days_in_months[m - 1]
    total_days += day
    return total_days

print(day_of_year(2000, 12, 31))