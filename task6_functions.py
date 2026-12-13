# Function 

# Task 1

# Write your own function called sort_alph(), which takes a list of strings as input and returns as output a list of strings in all lowercase that has been sorted alphabetically. After creating the function, call it and pass the familiar animals list as input. Wrap the call in a print() function to display the output from sort_alph().

animals = ['Koala', 'antelope', 'Gibbon', 'Alligator', 'manatee', 'Capybara']

def sort_alph(words):
    sorted_words = []
    for word in words:
        sorted_words.append(word.lower())
    
    return sorted(sorted_words)
print(sort_alph(animals))


# Task 2

# Write a function called categorize_score() that takes a single number as a parameter and returns a string category based on the following rules:

# Return 'excellent' if the score is 90 or above
# Return 'passing' if the score is 60 or above (but below 90)
# Return 'failing' for anything below 60
# After defining the function, call it with the value 73 and print the result.

def categorize_score(score):
    if score >= 90:
        return'excellent'
    if score >= 60: 
        return'passing'
    return'failing'
print(categorize_score(73))

# Task 3 

# Write a sort_animals() function that includes a flag parameter called lowercase=. This flag will control whether the function converts all strings to lowercase before sorting. The default value is True.

# Inside the if block, loop through the list and append each name converted to lowercase.
# Inside the else block, copy the original list without changing the case.
# After the if/else, sort the list and return it.

# List of animals
animals = ['Koala', 'antelope', 'Gibbon', 'Alligator', 'manatee', 'Capybara']

# Function to sort animals and optionally change their case
def sort_animals(animals_list, lowercase=True):
    sorted_animals = []
    
    if lowercase:
        # Convert each animal name to lowercase before sorting
        for animal in animals_list:
            sorted_animals.append(animal.lower())
    else:
        # Keep the original case and add to the sorted list
        sorted_animals = animals_list
    
    # Sort the list
    sorted_animals = sorted(sorted_animals)
    
    return sorted_animals

# Example calls to test the function
sorted_lowercase = sort_animals(animals)
sorted_original_case = sort_animals(animals, lowercase=False)

print(sorted_lowercase)
print(sorted_original_case)


# Task 4

# Task: Analyzing a Number
Write a function called analyze_number that takes an integer and returns three values:

# a string indicating whether the number is "positive", "negative", or "zero"
# the square of the number
# the cube of the number
# Use separate return statements inside if/elif/else to return different results based on the input. After defining the function, call it with 5 and print the result.

def analyze_number(num):
    
    square = num ** 2
    cube = num ** 3

    if num > 0:
        return "positive", square, cube
    elif num < 0:
        return "negative", square, cube
    else:
        return "zero", square, cube

result, square, cube = analyze_number(5)
print(f"{result}: square = {square}, cube = {cube}")

# Task 5

# The variable raw_data contains a messy column header from a data export. Use string methods to clean it up: remove the leading and trailing whitespace, convert it to lowercase, and replace all spaces with underscores. Assign the cleaned result to a variable called clean_column

raw_data = '   Total Revenue Q3   '

clean_column = raw_data

clean_column = raw_data.strip().lower().replace(" ", "_")

# write your code here
print(clean_column)
