# calculate share_bought and apple_price. Then make changes to message so that your output has the following numeric formatting
# Display share_bought as a percentage with no digits after the decimal
# Display apple_price as a decimal number with two digits after the decimal


total_price = 111
apples_total = 203
apples_bought = 98

share_bought = apples_bought/apples_total # calculate the share of apples that you bought
apple_price = total_price/apples_bought  # calculate the price of one apple

# make changes to format the numbers
message = f"I bought {share_bought:.0%} of the apples and paid {apple_price:.2f} per apple"
print(message)