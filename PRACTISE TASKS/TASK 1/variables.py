#create variables of different data types and print their values

name = "Vamsi"
Age = 22
salary = 50000.00 

print("Name:", name)
print("Age:", Age)
print("Salary:", salary)

#swap two variables without using a third variable.

x = 10
y = 20

print("Before swapping: x =", x, "y =", y)

x, y = y, x  # Swapping the values of x and y

print("After swapping: x =", x, "y =", y)

# Perform multiple assignment in a single line and print the values.

fruits, vegetables, grains = "Apple", "Carrot", "Rice"

print("Fruits:", fruits)
print("Vegetables:", vegetables)
print("Grains:", grains)

# List 10 valid and 10 invalid variable names with reasons.
'''
Valid variable names (examples and reasons):
1. first_name  — starts with a letter, uses underscore, lowercase (recommended style).
2. lastName    — starts with a letter, camelCase is allowed in Python (style choice).
3. total_score — descriptive, uses letters and underscore (PEP8-friendly).
4. _private_var— starts with underscore (commonly used for internal/private variables).
5. value2      — contains a digit but does not start with one (allowed).
6. is_active   — boolean-style name (good readability).
7. user_id     — uses underscore and letters (clear and allowed).
8. temperature_celsius — long descriptive name, lowercase with underscores.
9. PI_approx   — uppercase letters and underscore are allowed (constants often uppercase).
10. data_list  — plural descriptive name for a list variable.

Invalid variable names (examples and reasons):
1. 1st_place   — starts with a digit (invalid identifier).
2. total-score — contains a hyphen/minus sign (not allowed in identifiers).
3. user name   — contains a space (spaces not allowed).
4. class       — reserved keyword in Python (cannot be used as variable name).
5. for         — reserved keyword (invalid as identifier).
6. salary$     — contains a dollar sign (special characters not allowed).
7. name!       — contains an exclamation mark (not allowed).
8. def         — reserved keyword (cannot be used as variable name).
9. -count      — starts with a hyphen (invalid identifier).
10. @email     — starts with @ (special character, invalid).

'''