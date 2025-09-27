x = int(input("Enter angle 1: "))
y = int(input("Enter angle 2: "))
z = int(input("Enter angle 3: "))

# Check if all angles are positive and their sum is 180
if x > 0 and y > 0 and z > 0 and (x + y + z == 180):
    print("Valid triangle")
else:
    print("Invalid triangle")
