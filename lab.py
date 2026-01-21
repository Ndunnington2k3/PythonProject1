import math

print("This is my lab output.")
print()

radius_circle = 5
area_circle = math.pi * radius_circle ** 2
print("Area of circle=", area_circle)

radius_sphere = 3
volume_sphere = (4 / 3) * math.pi * radius_sphere ** 3
print("Volume of sphere=", volume_sphere)

a = 3
b = 4
hypotenuse = math.sqrt(a ** 2 + b ** 2)
print("Hypotenuse =", hypotenuse)

print()

full_name = "Nicholas Dunnington"
print("Full name non-concat =", full_name)
print("Length of full name =", len(full_name))

firstname = "Nicholas"
lastname = "Dunnington"

concat_name = firstname + " " + lastname

print("concat name =", concat_name)

print()

age = 22
height_feet = 6
height_inches = height_feet * 12
weight_lbs = 200 #I'm working on it lol

print("Age =", age)
print("Height in feet =", height_feet)
print("Height in inches =", height_inches)
print("Weight =", weight_lbs)

BMI = (weight_lbs / (height_inches ** 2)) * 703
print("BMI =", BMI)
print("I need to lose a bit more weight!")