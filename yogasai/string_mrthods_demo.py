#lower
original = "Hello world"
lowered = original.lower()
print("lowercase: ", lowered)

# upper method
uppered = original.upper()
print("uppercase: ", uppered)

#strip() method
messy = " python "
cleaned = messy.strip()
print("After strip: ", cleaned)

#replace() method
text = "java is powerful"
updated = text.replace( "java", "python")
print("After replace: ", updated)

#split() method
sentence = "python is easy to learn"
words = sentence.split()
print("split result: ", words)

# find() method
text = "Learning python is fun"
position = text.find("python")
print("Found at index: ", position)

# title() method
heading = "welcome to python programing"
formatted = heading.title()
print("Title: ", formatted)

# capitalize() mrthod
msg = "hello WORLD"
cleaned = msg.capitalize()
print("Capitalize result: ", cleaned)

# startswith() method
greeting = "Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))

#endswith() mrthod
print(greeting.endswith("everyone"))
print(greeting.endswith("Hello"))

# count() method
sentence = "python is easy. python is powerful. python is popular."
count = sentence.count("python")
print("total count: ", count)

#isalpha() method
name = "python"
print(name.isalpha())

mixed = "python3"
print(mixed.isalpha())

#isdigit() method
num = "2025"
print(num.isdigit())

bad_input = "year2025"
print(bad_input.isdigit())

# isalnum() method
code = "abc123"
print(code.isdigit())

value = "abc 123"
print(value.isdigit())

#join() method
words = ["python", "is", "awesome"]
words = " ".join(words)
print(words)