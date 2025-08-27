import random

# Character pools
alphabets = [
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+']

# Collect user input
letters_count = int(input("How many letters do you want? "))
numbers_count = int(input("How many numbers do you want? "))
symbols_count = int(input("How many symbols do you want? "))

# Build password list
password = []

for _ in range(letters_count):
    password.append(random.choice(alphabets))

for _ in range(numbers_count):
    password.append(random.choice(numbers))

for _ in range(symbols_count):
    password.append(random.choice(symbols))

# Shuffle and join
random.shuffle(password)
final_password = "".join(password)

print(f"\nYour generated password is: {final_password}")
