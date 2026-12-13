# Dictionaries

# Task 1

# Add data for J.M. Smucker’s stock price to the coffee stocks dictionary. This company owns the Folgers coffee brand. Their all-time high stock price was $159.22, and their stock ticker symbol is SJM. Also, it looks like there’s a typo in the Starbucks data below. Update the value for SBUX so that it has the correct price of $120.29. 


coffee_stocks = {'SBUX': 1.2029, 'DNKN': 106.48, 'BROS': 76.25}

coffee_stocks['SJM'] = 159.22
coffee_stocks['SBUX'] =120.29

print(coffee_stocks)


# Task 2

# there is a typo for the Dunkin’ Donuts stock ticker symbol. It should be 'DNKN' instead of 'DKNN'. Use pop() to remove the incorrect item, but assign the price value to a variable called dnkn_price. Use that variable to add a new item to coffee_stocks with the correct key for Dunkin’ Donuts.

coffee_stocks = {'SBUX': 120.29, 'DKNN': 106.48, 'BROS': 76.25}

dnkn_price = coffee_stocks.pop('DKNN')
coffee_stocks['DNKN'] = dnkn_price

print(coffee_stocks)

# Task 3

# create a dictionary of lists that represents a table with three columns: 'company', 'price', and 'year'.
# Assign the dictionary to a variable called ath_data.
# Print the year 2020.

ticker = ['SBUX', 'DNKN', 'BROS']
ath_price = [120.29, 106.48, 76.25]
ath_year = [2021, 2020, 2021]

ath_data = {'company': ticker, 'price': ath_price, 'year': ath_year}

print(ath_data['year'][1])

# Task 4

# Create a list of dictionaries using the coffee stock ticker symbols, their ATH prices, and the years those prices were reached. The column names of the table are the same as before: 'company', 'price', and 'year'.
# Assign the table to a variable called ath_data.
# Print the value 120.29.

# Ticker symbols:  'SBUX' -- 'DNKN' -- 'BROS'
# ATH prices    :  120.29 -- 106.48 --  76.25
# ATH years     :    2021 --   2020 --   2021
ath_data = [
    {'company': 'SBUX', 'price': 120.29, 'year': 2021},
    {'company': 'DNKN', 'price': 106.48, 'year': 2020},
    {'company': 'BROS', 'price': 76.25, 'year': 2021}
]

print(ath_data[0]['price'])



