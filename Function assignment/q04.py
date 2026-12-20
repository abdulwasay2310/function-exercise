import math

def circle_stats(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
        
    area = math.pi * (radius ** 2)
    circumference = 2 * math.pi * radius
    
    return area, circumference

# Example usage:
r = 5
circle_area, circle_circumference = circle_stats(r)

print(f"Radius: {r}")
print(f"Area: {circle_area:.2f}")
print(f"Circumference: {circle_circumference:.2f}")
