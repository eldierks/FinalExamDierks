#Program Name: Sprint1_Implementation
#Course: IT3883
#Student Name: Erica Dierks
#Assignment: Final Exam
#Date: 12/10/26

total_cents = 0

sentence = input("Enter an amount of coins: ")

coin_groups = sentence.split(" and ")

for group in coin_groups:
    quantity, denomination = group.split()
    quantity = int(quantity)

    if denomination == "penny" or denomination == "pennies":
        total_cents += quantity
    elif denomination == "nickel" or denomination == "nickels":
        total_cents += quantity * 5
    elif denomination == "dime" or denomination == "dimes":
        total_cents += quantity * 10
    elif denomination == "quarter" or denomination == "quarters":
        total_cents += quantity * 25

total_dollars = total_cents/100
print(f"{total_dollars:.2f}")
