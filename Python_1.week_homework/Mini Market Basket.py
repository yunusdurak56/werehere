# Mini market basket
products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}
basket = []
total = 0

for _ in range(4):
    urun = input("Urun gir: ").strip().lower()
    basket.append(urun)
    if urun in products:
        total += products[urun]
    else:
        print(f"Uyari: '{urun}' urunu bulunamadi.")

print("Your basket:", ", ".join(basket))
print("Total price:", total, "TL")

