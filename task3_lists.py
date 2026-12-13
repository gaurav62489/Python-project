# Lists

# Task 1

# The list below is missing the year. Use insert() to add the value 2008 at index 1 (between the title and the genre), then print the updated list.

movie = ['The Dark Knight', 'action', 152, 8.9]
movie.insert(1, 2008)

print(movie)

# Task 2

# You have two shopping lists from different stores. Merge them into a single list called full_list using the + operator, then print it.

store_a = ['milk', 'eggs', 'bread']
store_b = ['apples', 'chicken', 'rice']

full_list = store_a + store_b

print(full_list)

# Task 3

# The tuple colors stores a set of colors. You need to add 'green' to it — but tuples are immutable! Convert colors to a list, append 'green', then convert it back to a tuple. Print the final tuple.

colors = ('red', 'blue', 'yellow')
colors = list(colors)
colors.append('green')
(colors) = tuple(colors)
# write your code here
print(colors)