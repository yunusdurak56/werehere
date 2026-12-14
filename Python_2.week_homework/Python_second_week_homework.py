# 1. Başlangıç Verileri (Bellekte tutulan örnek veriler)
# Her filmin türleri (set), seansları (tuple listesi: saat, fiyat, kalan koltuk) ve satılan bileti var.
movies = {
    "Dune": {
        "genres": {"Sci-Fi", "Adventure"},
        "showtimes": [("18:00", 12.0, 40), ("21:00", 14.0, 30)],
        "tickets_sold": 0,
    },
    "Superbad": {
        "genres": {"Comedy"},
        "showtimes": [("16:30", 8.0, 25)],
        "tickets_sold": 0,
    },
}

# Büfe menüsü -> {ürün_adı: fiyat}
snack_menu = {
    "Popcorn": 6.0,
    "Soda": 3.5,
    "Nachos": 7.5,
}

# Müşteriler -> {müşteri_adı: [geçmiş_sipariş_listesi]}
customers = {
    "Ali": [],
    "Ayse": [],
}

# Ücret oranları -> tuple (%5 service fee, %2 booking fee, %1 city tax)
fee_rates = (0.05, 0.02, 0.01)


# 2. Recursive Ücret Hesabı (%5 -> %2 -> %1)
def add_next_fee(total, rates, i=0):
    # Durma şartı: tüm oranlar uygulandıysa sonucu döndür
    if i == len(rates):
        return total

    # Şu anki oranı al ve mevcut tutarın üzerine ekle
    rate = rates[i]
    new_total = total + (total * rate)

    # Bir sonraki oran için fonksiyonu tekrar çağır
    return add_next_fee(new_total, rates, i + 1)


# 3. Film Ekleme ve Arama (set, tuple, filter + lambda)
def add_movie(movies_dict, title, genres_list, showtimes_list):
    clean_genres = set(g.strip() for g in genres_list if g.strip())
    movies_dict[title] = {
        "genres": clean_genres,
        "showtimes": list(showtimes_list),
        "tickets_sold": 0,
    }


def find_movies_by_genre(movies_dict, target_genre):
    genre_lower = target_genre.strip().lower()
    matched = list(
        filter(
            lambda item: any(g.lower() == genre_lower for g in item[1]["genres"]),
            movies_dict.items(),
        )
    )
    return [name for name, _ in matched]


def find_movies_by_max_price(movies_dict, max_price):
    matched = list(
        filter(
            lambda item: any(show[1] <= max_price for show in item[1]["showtimes"]),
            movies_dict.items(),
        )
    )
    return [name for name, _ in matched]


# 4. Sipariş Oluşturma, Bilet Seçme ve Büfe Ekleme
def create_empty_order(customer_name):
    return {
        "customer": customer_name,
        "movie_title": None,
        "show_index": None,
        "ticket_price": 0.0,
        "tickets_count": 0,
        "snacks": [],  # (ürün_adı, adet, birim_fiyat) tuple listesi
    }


def select_tickets(order, movies_dict, movie_title, show_index, seats_wanted):
    if movie_title not in movies_dict:
        return False, "Movie not found."

    showtimes = movies_dict[movie_title]["showtimes"]
    if show_index < 0 or show_index >= len(showtimes):
        return False, "Invalid showtime selection."

    if seats_wanted <= 0:
        return False, "Ticket count must be greater than 0."

    start_time, price, available_seats = showtimes[show_index]
    if seats_wanted > available_seats:
        return False, f"Not enough seats available ({available_seats} left)."

    order["movie_title"] = movie_title
    order["show_index"] = show_index
    order["ticket_price"] = price
    order["tickets_count"] = seats_wanted
    return True, f"Added {seats_wanted} ticket(s) for {movie_title} at {start_time}."


def add_snack_to_order(order, menu_dict, snack_name, quantity):
    if snack_name not in menu_dict:
        return False, "Snack item not found in menu."

    if quantity <= 0:
        return False, "Quantity must be greater than 0."

    unit_price = menu_dict[snack_name]
    order["snacks"].append((snack_name, quantity, unit_price))
    return True, f"Added {quantity}x {snack_name} to order."

from functools import reduce


def get_tickets_subtotal(order):
    """Bilet ara toplamını hesaplar."""
    return order["tickets_count"] * order["ticket_price"]


def get_snacks_subtotal(order):
    """Büfe ürünlerinin toplamını map() ve reduce() ile hesaplar."""
    if not order["snacks"]:
        return 0.0
    line_totals = list(map(lambda item: item[1] * item[2], order["snacks"]))
    return reduce(lambda acc, val: acc + val, line_totals, 0.0)


def update_seats_and_sales(order, movies_dict):
    """Seanstaki kalan koltuğu azaltır ve satılan bilet sayısını artırır."""
    title = order["movie_title"]
    idx = order["show_index"]
    count = order["tickets_count"]

    start_time, price, seats_left = movies_dict[title]["showtimes"][idx]
    movies_dict[title]["showtimes"][idx] = (start_time, price, seats_left - count)
    movies_dict[title]["tickets_sold"] += count


def save_to_customer_history(order, customers_dict, final_total):
    """Tamamlanan siparişi müşterinin geçmişine kaydeder."""
    cust_name = order["customer"]
    if cust_name not in customers_dict:
        customers_dict[cust_name] = []

    record = (
        order["movie_title"],
        order["tickets_count"],
        len(order["snacks"]),
        round(final_total, 2),
    )
    customers_dict[cust_name].append(record)


def print_receipt(order, tickets_sub, snacks_sub, subtotal, final_total):
    """Sütunları düzgün hizalanmış fiş yazdırır."""
    print("\n" + "=" * 42)
    print(f"{'DOWNTOWN CINEMA - RECEIPT':^42}")
    print("=" * 42)
    print(f"{'Customer:':<28} {order['customer']:>12}")
    print(f"{'Movie:':<28} {str(order['movie_title']):>12}")
    print("-" * 42)
    print(f"{'Tickets (' + str(order['tickets_count']) + ')':<28} {tickets_sub:>11.2f}$")
    for snack_name, qty, unit_price in order["snacks"]:
        line_cost = qty * unit_price
        label = f"{snack_name} (x{qty})"
        print(f"{label:<28} {line_cost:>11.2f}$")
    print("-" * 42)
    print(f"{'Subtotal':<28} {subtotal:>11.2f}$")
    print(f"{'Total (after 5%, 2%, 1%)':<28} {final_total:>11.2f}$")
    print("=" * 42 + "\n")


def checkout_order(order, movies_dict, customers_dict, rates):
    """Ödeme adımını yönetir; film seçilmemişse uyarır."""
    if order["movie_title"] is None or order["tickets_count"] <= 0:
        print("Error: No movie/tickets selected in the current order yet.")
        return order

    tickets_sub = get_tickets_subtotal(order)
    snacks_sub = get_snacks_subtotal(order)
    subtotal = tickets_sub + snacks_sub
    final_total = add_next_fee(subtotal, rates)

    update_seats_and_sales(order, movies_dict)
    save_to_customer_history(order, customers_dict, final_total)
    print_receipt(order, tickets_sub, snacks_sub, subtotal, final_total)

    return create_empty_order(order["customer"])


def show_customer_history(customers_dict, customer_name):
    """Müşterinin geçmiş siparişlerini gösterir."""
    if customer_name not in customers_dict:
        print("Error: Customer not found.")
        return

    history = customers_dict[customer_name]
    if not history:
        print(f"No past orders found for {customer_name}.")
        return

    print(f"\n--- Order History: {customer_name} ---")
    for movie_title, t_count, snack_count, total in history:
        print(f"Movie: {movie_title} | Tickets: {t_count} | Snacks: {snack_count} | Total: {total:.2f}$")


def show_popularity_report(movies_dict):
    """Filmleri satılan bilet sayısına göre çoktan aza sıralar."""
    ranked = sorted(
        movies_dict.items(),
        key=lambda item: item[1]["tickets_sold"],
        reverse=True,
    )
    print("\n--- Popularity Report (Top Selling Movies) ---")
    for rank, (title, info) in enumerate(ranked, start=1):
        print(f"{rank}. {title} - {info['tickets_sold']} ticket(s) sold")


def run_menu():
    """Gişe görevlisi için basit konsol menüsü."""
    customer_name = input("Enter customer name (e.g. Ali): ").strip() or "Guest"
    current_order = create_empty_order(customer_name)

    while True:
        print("\n1. Add Movie")
        print("2. Find Movie by Genre")
        print("3. Find Movie by Max Price")
        print("4. Select Tickets")
        print("5. Add Snack")
        print("6. Checkout")
        print("7. Customer History")
        print("8. Popularity Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Movie title: ").strip()
            genres_raw = input("Genres (comma separated, e.g. Comedy, Sci-Fi): ")
            time_str = input("Showtime (e.g. 19:30): ").strip()
            try:
                price = float(input("Ticket price: "))
                seats = int(input("Total seats: "))
                add_movie(movies, title, genres_raw.split(","), [(time_str, price, seats)])
                print("Movie added.")
            except ValueError:
                print("Error: Please enter valid numbers for price and seats.")

        elif choice == "2":
            genre = input("Genre to search: ").strip()
            found = find_movies_by_genre(movies, genre)
            if not found:
                print("No movies found for that genre.")
            else:
                print("Matching movies:", ", ".join(found))

        elif choice == "3":
            try:
                max_p = float(input("Maximum ticket price: "))
                found = find_movies_by_max_price(movies, max_p)
                if not found:
                    print("No movies found under that price.")
                else:
                    print("Matching movies:", ", ".join(found))
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "4":
            title = input("Movie title: ").strip()
            if title not in movies:
                print("Error: Movie does not exist.")
                continue
            for i, (st, pr, sl) in enumerate(movies[title]["showtimes"]):
                print(f"  [{i}] {st} - {pr:.2f}$ ({sl} seats left)")
            try:
                s_idx = int(input("Showtime index: "))
                qty = int(input("How many seats? "))
                ok, msg = select_tickets(current_order, movies, title, s_idx, qty)
                print(msg)
            except ValueError:
                print("Error: Please enter valid numbers.")

        elif choice == "5":
            print("Snacks:", ", ".join(f"{k} ({v:.2f}$)" for k, v in snack_menu.items()))
            s_name = input("Snack name: ").strip()
            try:
                qty = int(input("Quantity: "))
                ok, msg = add_snack_to_order(current_order, snack_menu, s_name, qty)
                print(msg)
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "6":
            current_order = checkout_order(current_order, movies, customers, fee_rates)

        elif choice == "7":
            c_name = input("Customer name: ").strip()
            show_customer_history(customers, c_name)

        elif choice == "8":
            show_popularity_report(movies)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    run_menu()