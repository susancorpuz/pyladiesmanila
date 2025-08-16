# coffee.py

# Ask for the number of  coffee per day
coffee_per_day = int(input("Please enter how many cups of coffee you drink in a day: "))
# Ask for days until the workshop
days_until_workshop = int(input("How many days until the workshop? "))
# Calculate total cups
total_cups = coffee_per_day * days_until_workshop

# Show result
print(f"\nYou will drink {total_cups} cups of coffee before the workshop.")

# Provide feedback based on total cups
if total_cups == 0:
    print("Ows? Pero ubos pera sa milktea!")
elif total_cups <= 10:
    print("Talaga lang!")
elif total_cups <= 50:
    print("Puede na.")
elif total_cups <= 100:
    print("Ok ka lang?")
else:
    print("Wow! Coffee addict!")
