def lb_to_kg(lb):
    return lb * 0.45359237

def ft_to_m(ft):
    return ft * 0.3048

def ft_and_inch_to_m(ft, inch = 0.0):
    return ft_to_m(ft) + inch * 0.0254

def m_to_ft(m):
    return m / 0.3048

def m_to_ft_and_inch(m):
    ft = int(m_to_ft(m))
    inch = (m_to_ft(m) - ft) * 12
    return ft, inch

def bmi(weight, height):
    if height < 1.0 or height > 2.5 or weight < 20 or weight > 200:
        return None

    return weight / height ** 2

print(bmi(weight = lb_to_kg(176), height = ft_and_inch_to_m(5, 7)))
print(m_to_ft_and_inch(1.74))