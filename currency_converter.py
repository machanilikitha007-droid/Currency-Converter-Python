print("===== CURRENCY CONVERTER =====")

print("1. USD to INR")
print("2. INR to USD")
print("3. EUR to INR")
print("4. INR to EUR")

choice = input("Enter your choice: ")
amount = float(input("Enter amount: "))

if choice == "1":
    result = amount * 87
    print("USD:", amount)
    print("INR:", result)

elif choice == "2":
    result = amount / 87
    print("INR:", amount)
    print("USD:", round(result, 2))

elif choice == "3":
    result = amount * 101
    print("EUR:", amount)
    print("INR:", result)

elif choice == "4":
    result = amount / 101
    print("INR:", amount)
    print("EUR:", round(result, 2))

else:
    print("Invalid choice.")
