# Experiment 7: Find email addresses using Regular Expressions

import re

def find_emails(text):
    pattern = r'[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}'
    return re.findall(pattern, text)


text = "Contact abc@gmail.com or xyz@yahoo.com for details."

emails = find_emails(text)

print("Email addresses found:")
for email in emails:
    print(email)
