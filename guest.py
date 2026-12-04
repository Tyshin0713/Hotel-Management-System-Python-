import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "rooms.txt")

MAX_ROOMS = 5
MAX_ROOMS_PER_TYPE = 5  

MATTRESS_OPTIONS = "pocket spring|memory foam|latex|NULL"
VIEW_OPTIONS = "sea view|garden view|near elevator|NULL"

mattress_options = MATTRESS_OPTIONS.split("|")
view_options = VIEW_OPTIONS.split("|")


ROOM_TYPES = {
    "classic queen": {"price": 120, "pax": 2},
    "superior king": {"price": 180, "pax": 4},
    "family room": {"price": 250, "pax": 6},
    "junior suite": {"price": 300, "pax": 3},
    "connecting rooms":{"price":300,"pax":10},
    "city view twin":{"price":160,"pax":2},
    "two-bedroom suite":{"price":450,"pax":8}
}


def init_file():
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w") as f:
            f.write("Booking_id|Guest|CheckIn|CheckOut|Status|Price|Pax|Mattress|View\n")


def read_reservation():
    reservations = []
    with open(FILE_PATH, "r") as f:
        lines = f.readlines()

    for i, line in enumerate(lines):
        if i == 0:
            continue
        if line.strip():
            reservations.append(line.strip().split("|"))

    return reservations


def write_reservation(reservations):
    with open(FILE_PATH, "w") as f:
        f.write("Booking_id|Guest_name|Checkindate|Checkoutdate|Status|total_amount|Pax|mattress_preference|view_preference\n")
        for r in reservations:
            while len(r) < 9:
                r.append("NULL")
            f.write("|".join(r) + "\n")


def generate_booking_id():
    return f"B{len(read_reservation()) + 1:03d}"


def is_date_overlap(req_in, req_out, book_in, book_out):
    return not (req_out <= book_in or req_in >= book_out)


def count_booked(ci, co):
    reservations = read_reservation()
    booked = 0
    for r in reservations:
        if r[4].lower() in ["booked", "paid"]:
            if is_date_overlap(ci, co, int(r[2]), int(r[3])):
                booked += 1
    return booked


def show_available_rooms(check_in, check_out):
    reservations = read_reservation()

    print("\n-- ROOMS --")
    print(f"{'Room Name':<20} | {'Max Pax':<10} | {'Price':<10}")
    print("-" * 50)

    total_booked = 0
    total_available = 0

    for room_name, room in ROOM_TYPES.items():
        booked_count = 0

        for r in reservations:
            if len(r) < 6:
                continue

            try:
                r_in = int(r[2])     
                r_out = int(r[3])    
                status = r[4].lower()
                total_price = int(r[5])

                nights = r_out - r_in
                if nights <= 0:
                    continue

                price_per_night = total_price / nights

                # Match room by price per night
                if abs(price_per_night - room["price"]) < 1:
                    if status in ["booked", "paid"]:
                        if is_date_overlap(check_in, check_out, r_in, r_out):
                            booked_count += 1

            except:
                continue

        available = MAX_ROOMS_PER_TYPE - booked_count
        if available < 0:
            available = 0

        print(f"{room_name:<20} | {room['pax']:<10} | RM{room['price']:<8}")

        total_booked += booked_count
        total_available += available

    print("-" * 50)
    print(f"Total rooms booked: {total_booked}")
    print(f"Total rooms available: {total_available}")
    print(f"Hotel capacity: {MAX_ROOMS_PER_TYPE * len(ROOM_TYPES)} rooms")




def make_reservation():
    try:
        ci = int(input("Check-in (YYYYMMDD): "))
        co = int(input("Check-out (YYYYMMDD): "))
        if co <= ci:
            print("Check-out date must be after check-in date!")
            return
    except:
        print("Invalid date!")
        return

    guest = input("Guest name: ").strip()
    
    # Show room types in table format with headers
    print("\nRoom Types:")
    print("-" * 35)
    print(f"{'Room Type':<15} {'total_amount':<10} {'Pax':<8}")
    print("-" * 35)
    
    for room_type_name, room_details in ROOM_TYPES.items():
        print(f"{room_type_name:<15} RM{room_details['price']:<9} {room_details['pax']:<8}")
    print("-" * 35)
    
    # Select room type
    selected_room = input("Choose room type: ").lower().strip()
    if selected_room not in ROOM_TYPES:
        print("Invalid room type!")
        return
    
    # Get room details
    room_info = ROOM_TYPES[selected_room]
    
    # Get number of guests
    try:
        pax = int(input("Number of guests: "))
        if pax <= 0:
            print("Number of guests must be positive!")
            return
    except:
        print("Invalid pax!")
        return
    
    # Check max capacity
    if pax > room_info["pax"]:
        print("Too many guests for this room type!")
        return

    print(f"\nMattress options: {MATTRESS_OPTIONS}")
    mattress = input("Choose mattress (or Enter for NULL): ").lower().strip()
    if mattress not in mattress_options:
        mattress = "NULL"

    print(f"\nView options: {VIEW_OPTIONS}")
    view = input("Choose view (or Enter for NULL): ").lower().strip()
    if view not in view_options:
        view = "NULL"

    nights = (co - ci)
    if nights <= 0:
        print("Invalid date range!")
        return
        
    # Use selected room type price
    price = nights * room_info["price"]

    new = [
        generate_booking_id(),
        guest,
        str(ci),
        str(co),
        "Booked",
        str(price),
        str(pax),
        mattress,
        view
    ]

    reservations = read_reservation()
    reservations.append(new)
    write_reservation(reservations)

    print("\nBooking successful!")
    print("Booking_id:", new[0])
    print("Room Type:", selected_room.title())
    print(f"Check-in: {ci}, Check-out: {co}")
    print(f"Total amount: RM{price}")


def cancel_reservation():
    bid = input("Enter Booking_id: ").upper()
    reservations = read_reservation()
    
    found = False
    
    for r in reservations:
        if r[0] == bid:
            if r[4] == "Booked":
                r[4] = "Cancelled"
                write_reservation(reservations)
                print("Cancelled successfully!")
                found = True
                break
            elif r[4] == "Cancelled":
                print("Booking is already cancelled!")
                found = True
                break
            elif r[4] == "Paid":
                print("Cannot cancel a paid booking!")
                found = True
                break
    
    if not found:
        print("Booking_id not found!")


def view_payment_history():
    reservations = read_reservation()

    if not reservations:
        print("No payment history.")
        return

    print("\n-- PAYMENT HISTORY --")
    print("booking_id | Guest_name | Room | Checkindate | Checkoutdate | Pax | Status | total_amount|Mattress|View")
    print("-" * 90)

    for r in reservations:
        print(f"{r[0]:5} | {r[1]:10} | {r[2]:17} | "
              f"{r[3]:8} | {r[4]:8} | {r[5]:3} | "
              f"{r[6]:9} | {r[7]}")


def menu():
    print("=" * 60)
    print("\n1. Manage guests")
    print("2. Make reservation")
    print("3. Cancel reservation")
    print("4. View payment history")
    print("5. Exit")
    print("=" * 60)


def main_guest():
    init_file()

    while True:
        menu()
        choice = input("Select: ")

        if choice == "1":
            try:
                ci = int(input("Check-in date (YYYYMMDD): "))
                co = int(input("Check-out date (YYYYMMDD): "))
                if co <= ci:
                    print("Check-out date must be after check-in date!")
                else:
                    show_available_rooms(ci, co)
            except:
                print("Invalid data input!") 
          

        elif choice == "2":
            make_reservation()

        elif choice == "3":
            cancel_reservation()

        elif choice == "4":
            view_payment_history()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


# if __name__ == "__main__":
#     main_guest()