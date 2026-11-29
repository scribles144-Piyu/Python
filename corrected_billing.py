def add_to_order(i):
    match i:
        case 1:
            return "Masala Dosa"
        case 2:
            return "Veg Sandwich"
        case 3:
            return "Chowmein"
        case _:
            return ""


def calculate_total(i):
    match i:
        case 1:
            return 80
        case 2:
            return 50
        case 3:
            return 70
        case _:
            return 0


def apply_discount(t):
    if t > 500:
        t = t - t * 10 / 100
    return t


print("1. Masala Dosa - Rs. 80")
print("2. Veg Sandwich - Rs. 50")
print("3. Chowmein - Rs. 70")
print("4. EXIT")

order = []
total = 0

while True:
    i = int(input("Enter your choice: "))

    if i == 4:
        break

    if i>0 and i<4:
        item = add_to_order(i)
        order.append(item)
        total += calculate_total(i)
        print(item, "added to order")
    else:
        print("Invalid choice!")

print("\nYour Order:")
for item in order:
    print(item)

print("Total Bill: Rs.", total)

final_bill = apply_discount(total)
print("Final Bill after discount: Rs.", final_bill)