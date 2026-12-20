x = 10
def show():
 x = 5
 print("inside:", x)
show()
print("outside:", x)

# Assigning x = 5 inside show() creates a separate local variable that only exists inside the function, leaving the global x = 10 outside untouched.