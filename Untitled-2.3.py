# s ="Hello, World!"
# print(s.capitalize())


# S= "Hello ,{name}, you are {age} years old."
# print(S.format(name="Alice", age=30))

#space between first name and last name
full_name = ("Enter your first name and last name:")
space = full_name.find(" ")

#extract the first name and last name from the full name
first_name = full_name[:space]
last_name = full_name[space + 1:]

capitalize_first_name = first_name.capitalize()
capitalize_last_name = last_name.capitalize()


#print Hi followed by the first name and last name
print("Hi " + capitalize_first_name + " " + capitalize_last_name)

