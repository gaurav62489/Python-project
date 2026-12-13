# Loops

# Task 1

# Use a string method within the print() function to print each genre in all lowercase letters.

film_genres = ['SCIFI', 'drama', 'Thriller', 'comedy', 'Action']

for genre in film_genres:
    print(genre.lower())


# Task 2

# Write a for loop that goes through each item in revenue_strings, converts it to a float, and appends it to a new list called revenue_floats. Print revenue_floats after the loop.

revenue_strings = ['1200.50', '980.75', '1540.00', '870.25']

revenue_floats = []
for rev in revenue_strings:
    revenue_floats.append(float(rev))
    print(revenue_floats)


# Task 3

# The list departments contains department names with inconsistent capitalization. Initialize an empty list called clean_departments, then write a loop that goes through each name in departments, converts it to title case, and appends it to clean_departments. Print clean_departments after the loop.

departments = ['MARKETING', 'human resources', 'Engineering', 'data analytics', 'SALES']
clean_departments = []
for dept in departments:
    clean_departments.append (dept.title())
print(clean_departments)

# Task 4

# The list prices contains product prices as strings with a dollar sign. Use range() and len() to loop over the indices of prices and convert each item to a float (after removing the '$'). Replace each item in the list in place. Also, initialize a variable total to 0 before the loop and add each converted price to it. Print total and prices after the loop.

prices = ['$12.99', '$45.50', '$7.25', '$89.00']

total = 0
for i in range(len(prices)):
    prices[i] = float(prices[i].replace('$', ''))
    total = total + prices[i]

print(f"Total: {total}")
print(prices)


# Task 5

# Below is a variable called sept_sales that contains the September sales from a business. Write a set of conditional statements that print:

# 'low sales' if the sales were below $30,000
# 'okay sales' if the sales were at $30,000 or above, and below $100,000
# 'good sales' if the sales were $100,000 or above

sept_sales = 201922.71

if sept_sales < 30000: 
    print('low sales')
elif sept_sales >= 30000 and sept_sales <= 100000:
    print('okay sales')
else:
    print('good sales')

# Task 6

# A customer is applying for a store credit card. The variables age and credit_score contain their information. Write conditional statements that print:

# 'approved' if the customer is 18 or older and has a credit score of 650 or above
# 'denied - too young' if the customer is under 18
# 'denied - low credit' for all other cases

age = 25
credit_score = 580

if age >= 18 and credit_score >= 650:
    print('approved')
elif age < 18:
    print('denied - too young')
else:
    print('denied - low credit')


# Task 7

# Write a loop below that goes over the indices of the animals list and checks whether each one has an uppercase letter in its name. If it does, convert the item at that index to lowercase. Also, initialize a counter variable k before the loop and increment it by 1 every time you convert a name to lowercase.

animals = ['Koala', 'antelope', 'Gibbon', 'Alligator', 'manatee', 'Capybara']

k = 0
for i in range(len(animals)):
    if not animals[i].islower():
        animals[i] = animals[i].lower()
        k = k + 1

print(f"There were {k} animals with uppercase letters")
print(animals)

# Task 8

# The list transactions contains daily sales amounts. Write a loop that goes through each amount and builds two new lists: big_sales for amounts of $500 or more, and small_sales for everything else. Print both lists after the loop.

transactions = [120, 750, 45, 500, 320, 980, 60, 1200]

big_sales = []
small_sales = []

for amount in transactions:
    if amount >= 500:
        big_sales.append(amount)
    else:
        small_sales.append(amount)
print(f"Big sales: {big_sales}")
print(f"Small sales: {small_sales}")