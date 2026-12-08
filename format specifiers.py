# format specifiers = {value:flags} formats a value based on what flags are inserted in the format specifier. The flags are optional and can be used to modify the output of the value being formatted.

price1 = 9.997832
price2 = 19.99846
price3 = 1.93734

print(f"Price 1: {price1:.2f}")  # Formats price1 to 2 decimal places
print(f"Price 2: {price2:.3f}")  # Formats price2
print(f"Price 3: {price3:.1f}")  # Formats price3 to 1 decimal place
