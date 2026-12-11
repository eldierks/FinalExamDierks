#Program Name: Sprint2_Implementation
#Course: IT3883
#Student Name: Erica Dierks
#Assignment: Final Exam
#Date: 12/10/26

total_cents = 0
valid_input = True

sentence = input("Enter an amount of coins: ")

sentence = sentence.lower()
sentence = " ".join(sentence.split())

sentence = sentence.replace(", and" , " and ")
sentence = sentence.replace(", " , " and ")

coin_groups = sentence.split(" and ")

for group in coin_groups:
    parts = group.split()

    if len(parts) != 2:
        valid_input = False
        break

    quantity, denomination = parts

    if not quantity.isascii() or not quantity.isdigit():
        valid_input = False
        break

    quantity = int(quantity)

    if denomination == "penny" or denomination == "pennies":
        total_cents += quantity
    elif denomination == "nickel" or denomination == "nickels":
        total_cents += quantity * 5
    elif denomination == "dime" or denomination == "dimes":
        total_cents += quantity * 10
    elif denomination == "quarter" or denomination == "quarters":
        total_cents += quantity * 25
    else:
        valid_input = False
        break

if valid_input:
    total_dollars = total_cents / 100
    print(f"{total_dollars:.2f}")
else:
    print("Invalid input")
