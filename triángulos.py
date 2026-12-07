def is_a_triangle(a: float, b: float, c: float) -> bool:
    return a + b > c and b + c > a and c + a > b
 
def is_a_right_triangle(a: float, b: float, c: float) -> bool:
    if not is_a_triangle(a, b, c):
        return False
    if c > a and c > b:
        return c ** 2 == a ** 2 + b ** 2
    if a > b and a > c:
        return a ** 2 == b ** 2 + c ** 2
    if b > a and b > c:
        return b ** 2 == a ** 2 + c ** 2

def heron(a: float, b: float, c: float) -> float:
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5
 
def area_of_triangle(a: float, b: float, c: float) -> float | None:
    if not is_a_triangle(a, b, c):
        return None
    return heron(a, b, c)
 
 
print(area_of_triangle(1., 1., 2. ** .5)) 