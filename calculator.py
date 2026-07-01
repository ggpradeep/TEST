def add(A, B):
    return A + B
def subtract(A, B):
    return A - B
def multiply(A, B):
    return A * B
def divide(A, B):
    return A / B
print("Choose an operation")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("Enter one: 1/2/3/4")
num_1 = int(input("Enter your first number"))
num_2 = int(input("Enter your second number"))
if choice == "1":
    print(num_1, "+", num_2, "=", add(num_1, num_2))
elif choice == "2":
    print(num_1, "-", num_2, "=", subtract(num_1, num_2))
elif choice == "3":
    print(num_1, "*", num_2, "=", multiply(num_1, num_2))
elif choice == "4":
    print(num_1, "/", num_2, "=", divide(num_1, num_2))
else:
    print("INVALID!")