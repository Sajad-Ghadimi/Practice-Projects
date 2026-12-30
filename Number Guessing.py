import random

number = random.randint(1, 100)

a = int(input("Your number:"))

if a < number:
    print("Bro, your number is too small.")
elif a == number:
    print("Well done, you guessed correctly.")
else:
    print("Your number is very large.")

print(f"The computer's own number: {number}")
# ...
