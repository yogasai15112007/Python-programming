name = input("Enter your name:")
print("Hello, " + name + "!")

age = int(input("Enter your age: ")) # string - number
print("You will be ", age + 1, "next year.")

price = float(input("Enter the price: ")) #string - decimal number
discount = price * 0.1
print("Discount is: ", discount)

answer = input("Are you student? yes or not: ")
is_student = answer == "yes"
if is_student:
    print("welcome student")
else:
    print("hello guest")