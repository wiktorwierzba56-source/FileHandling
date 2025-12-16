# Calculates the total value of money spent
#
import re  # module for regular expressions

# file name with shopping report
email_file = 'report.txt'

# read the content of email (UTF-8 supports € sign)
with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

# regular expression pattern for amounts (e.g. €12.50, €3, €199)
pattern = r'€\d+(?:\.\d{2})?'

# extract numbers from email
# findall() returns a list
amounts = re.findall(pattern, email)

# calculate the total purchases
total = 0.0
for amount in amounts:
    total += float(amount.replace('€', ''))

# print result
print(f'Total amount spent: €{total:.2f}')
