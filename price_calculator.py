price = int(input("Price of one print: "))
quantity = int(input("How many prints? "))

total = price * quantity
print(f"Total: {total}")

if total > 500:
    print("Big order — give a discount")
else:
    print("Regular order")
