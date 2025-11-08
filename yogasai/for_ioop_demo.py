fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

for number in range(1,6):
    print(number)

text = "Hello world"
for letter in text:
    print(letter)

#break statement in for loap
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    if fruit == "banana":
        break
        print(fruit)

    #contine statement
    fruits = ["apple", "banana", "cherry"]
    for fruit in fruits:
        if fruit == "banana":
            continue
            print(fruit)
