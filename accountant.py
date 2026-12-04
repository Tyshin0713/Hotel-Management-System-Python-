def menu():
    print("==========================================================")
    print("\t1.Make payments.")
    print("\t2.Generate income and outstanding payment reports.")
    print("\t3.Generate monthly financial summary.")
    print("\t4.Text-based receipt generation.")
    print("\t5.Exit")
    print("==========================================================")

def part1():
    payment_file = "payment_record.txt"
    room_file="room_price.txt"
    existing_booking_ids = set()
    existing_booking_ids.clear()#clear and add paid later so only paid booking_id
    with open(payment_file, "r") as file:
        for line in file:
            Booking_id = line.split(",")[0]
            existing_booking_ids.add(Booking_id)
            
        while True:
            bookingID=(input("enter the BookingID for the booking u wish to pay:")).strip().upper()
            if bookingID in existing_booking_ids:
                print("This booking has already been paid,please enter bookingid for booking havent been paid.")   
            else:
                existing_booking_ids.add(bookingID)
                break


    room_price={}

    with open(room_file) as file:
        for line in file:
            parts= line .strip().split(',')
            if line.startswith("RoomName"):
                continue  # skip the header row                
            if len(parts)==3:  
                roomname=parts[0]    
                price=int(parts[1])
                room_price[roomname]=price
            
    print("""1. Classic Queen\n2. Superior King\n3. City View Twin\n4. Family Room\n5. Junior Suite\n6. Connecting Rooms\n7. Two-Bedroom Suite""")
    try:
        while True:
            roomname2record=input("Enter the room would you like record(1-7): ")
            if roomname2record=="1":
                roomname='Classic Queen'
                break
            elif roomname2record=="2":                    
                roomname='Superior King'
                break
            elif roomname2record=="3":
                roomname='City View Twin'
                break
            elif roomname2record=="4":
                roomname='Family Room'
                break
            elif roomname2record=="5":
                roomname='Junior Suite'
                break
            elif roomname2record=="6":
                roomname='Connecting Rooms'
                break
            elif roomname2record=="7":
                roomname='Two-Bedroom Suite'
                break
            else:
                print("Invalid room option")
        pricepernight=room_price[roomname]
    except KeyError:
        print("Room price not found")

    while True:
        try:
            num_night=int(input("enter the no.of night: "))
            if num_night <= 0:
                print("Nights must be positive")
            else:
                break
        except ValueError:
            print("Please enter a number")
    totalprice=num_night*pricepernight

    while True:
        print(""""1. credit card\n2. debit card \n3. e-wallet \n4. cash \n5. bank transfer""")
        paymentmethod=(input("enter 1-5: "))
        if paymentmethod=='1':
            Payment_method="credit card"
            break
        elif paymentmethod=='2':
            Payment_method="debit card"
            break
        elif paymentmethod=='3':
            Payment_method="e-wallet"
            break
        elif paymentmethod=='4':
            Payment_method="cash"
            break
        elif paymentmethod=='5':
            Payment_method="bank transfer"
            break
        else:
            print("invalid option, please choose from (1-5)")
    roomfile="rooms.txt"            
    found = False
    with open(roomfile) as file:
        for line in file:
            BookingID, Guest_name,CheckinDate, Checkoutdate,Status,total_amount,pax,mattress_preference,view_preference = line.strip().split("|")
            if bookingID == BookingID:
                found = True
                Status = Status.capitalize()
                if Status == "Booked":
                    try:
                        with open(payment_file, "a") as file:
                            file.write(
                                f"{bookingID},{roomname},{num_night},{pricepernight},{totalprice},{Payment_method}\n"
                            )
                        print("Payment recorded successfully")
                        updated_lines = []
                        with open(roomfile, "r") as file:
                            for line in file:
                                BookingID_f, Guest_name, CheckinDate, Checkoutdate, Status, total_amount, pax, mattress_preference, view_preference = line.strip().split("|")
                                if BookingID_f == bookingID:
                                    Status = "Paid"
                                    updated_line = updated_line = f"{BookingID_f}|{Guest_name}|{CheckinDate}|{Checkoutdate}|{Status}|{total_amount}|{pax}|{mattress_preference}|{view_preference}\n"
                                    updated_lines.append(updated_line)
                                else:
                                    updated_lines.append(line)
                        with open(roomfile, "w") as file:
                            file.writelines(updated_lines)
                        print("file is updated")

                    except IOError:
                        print("Failed to write payment record")
                elif Status=="Paid":
                    print("Booking is already paid.")
                elif Status == "Cancelled":
                    print("Booking is cancelled. Payment not allowed.")
                break

    if not found:
        print("No booking found")


def part2():
    while True:
        guest_payment_record='payment_record.txt'
        Income_per_room='income_record_4_each_room.txt'
        booking='rooms.txt'
        print("===================================")
        print("\t1.Generate income report")
        print("\t2.outstanding payment reports.")
        print("\t3.Exit")
        print("===================================")
        part2_choice=input("Please select one service only(1-3): ")
        #Generate income report
        if part2_choice=='1':
            total_income=0
            income_per_room = {
                "Classic Queen": 0,
                "Superior King": 0,
                "City View Twin": 0,
                "Family Room": 0,
                "Junior Suite": 0,
                "Connecting Rooms": 0,
                "Two-Bedroom Suite": 0
            }

            payment_method_count={
            'credit card':0,
            'debit card':0,
            'e-wallet':0,
            'cash' :0,
            'bank transfer':0
            }

            with open(guest_payment_record) as file:
                for line in file:
                    BookingID,RoomName,night,price,total,method= line.strip().split(',')
                    income=int(total)
                    total_income+=income
                    if RoomName in income_per_room:
                        income_per_room[RoomName]+=int(total)
                    if method in payment_method_count:
                        payment_method_count[method]+=1

            with open(Income_per_room, "w") as File:
                File.write(f'{income_per_room} \n')
            max_count4income=0
            for room in income_per_room:
                if income_per_room[room]>max_count4income:
                    max_count4income=income_per_room[room]
                    max_in_room=room
            highest_earning_room= []
            for room, income in income_per_room.items():
                if income == max_count4income:
                    highest_earning_room.append(room)


            booking_count = {
                "201":0,
                "202":0,
                "203":0,
                "204":0,
                "205":0,
                "301":0,
                "302":0,
                "303":0,
                "304":0,
                "305":0,
                "401":0,
                "402":0,
                "403":0,
                "404":0,
                "405":0,
                "501":0,
                "502":0,
                "503":0,
                "504":0,
                "505":0,
                "601":0,
                "602":0,
                "603":0,
                "604":0,
                "605":0,
                "601":0,
                "602":0,
                "603":0,
                "604":0,
                "605":0,
                "701":0,
                "702":0,
                "703":0,
                "704":0,
                "705":0,
                "801":0,
                "802":0,
                "803":0,
                "804":0,
                "805":0
            }
            
            with open("booking_record.txt") as file:
                lines = file.readlines()

                for i in range(0, len(lines), 6):
                    line= lines[i].strip() 
                    if line.startswith("Room Booked="):
                        RoomID = line.split("=")[1]# to get roomid only
                        if RoomID in booking_count: 
                            booking_count[RoomID]+=1
                    
            max_count4booking=max(booking_count.values())
            most_booked_rooms = []
            for RoomID,count in booking_count.items():
                if count==max_count4booking:
                    most_booked_rooms.append(RoomID)

            max_count4pay_method=0
            for paymethod in payment_method_count:
                if payment_method_count[paymethod]>max_count4pay_method:
                    max_count4pay_method=payment_method_count[paymethod]

            most_used_payment_method = []

            for paymethod, count in payment_method_count.items():
                if count ==max_count4pay_method:
                    most_used_payment_method.append(paymethod)

            print(f"""
            ----------- Income Report -----------
            Total income: {total_income}

            Income by room:
            Classic Queen: {income_per_room['Classic Queen']}
            Superior King: {income_per_room['Superior King']}
            City View Twin: {income_per_room['City View Twin']}
            Family Room: {income_per_room['Family Room']}
            Junior Suite: {income_per_room['Junior Suite']}
            Connecting Rooms: {income_per_room['Connecting Rooms']}
            Two-Bedroom Suite: {income_per_room['Two-Bedroom Suite']}

            Most booked room: {most_booked_rooms}
            Highest earning room: {highest_earning_room}
            Most used payment method: {most_used_payment_method}
            ------------------------------------
            """)

        #Generate outstanding payments report
        elif part2_choice=='2':
            outstanding_booking=[]
            with open(booking)as file:
                for line in file:
                    BookingID, Guest_name, CheckinDate, Checkoutdate, Status, total_amount, pax, mattress_preference, view_preference = line.strip().split("|")
                    if Status=='Booked':
                        outstanding_booking.append((BookingID,total_amount))
                        

            with open("outstanding.txt","w")as File:
                for booking in outstanding_booking:
                    File.write(f"{booking}\n")
            print("outstanding.txt have been updated")
            print("Outstanding bookings:")
            for b in outstanding_booking:
                print(b)
        elif part2_choice=='3':
            break

def part3():
    booking_file = "rooms.txt"
    payment_file = "payment_record.txt"

    monthly_bookings = 0
    paid_bookings = 0
    unpaid_bookings = 0
    monthly_income = 0

    rooms_income = {}
    with open(payment_file) as file:
        for line in file:
            BookingID,room,night,price,total,method= line .strip().split(',')
            Total=int(total)
        
            if room not in rooms_income:
                rooms_income[room]=0
            rooms_income[room]+=Total
            monthly_income+=Total
    with open(booking_file) as file:
        for line in file:
            BookingID, Guest_name, CheckinDate, Checkoutdate, Status, total_amount, pax, mattress_preference, view_preference = line.strip().split("|")
            if CheckinDate.startswith("202512"):
                monthly_bookings+=1
                if Status=='Paid':
                    paid_bookings+=1
                else:
                    unpaid_bookings+=1

    # ---- Print monthly summary ----
    print("\n------- Monthly Summary (December 2025) -------")
    print(f"Total Bookings: {monthly_bookings}")
    print(f"Paid Bookings: {paid_bookings}")
    print(f"Unpaid / Outstanding Bookings: {unpaid_bookings}")
    print(f"Total Income (Paid): RM {monthly_income}")

    print("\nIncome per Room:")
    for room, income in rooms_income.items():
        print(f"{room}: RM {income}")

    print("----------------------------------------------")

def part4():
    booking_file = "rooms.txt"
    payment_file = "payment_record.txt"

    booking_id = input("Enter Booking ID: ").strip().upper()
    receipt_date = input("Enter Receipt Date (YYYY-MM-DD): ")

    RoomID = None
    booking_data = None
    payment_data = None
    with open("booking_record.txt") as file:
        lines = file.readlines()
        for i in range(0, len(lines), 6):
            room_line= lines[i].strip()
            booking_line = lines[i+4].strip()
            if booking_line.startswith("Booking ID="):
                BookingID= booking_line.split("=")[1].strip()
                if BookingID== booking_id:
                    RoomID = room_line.split("=")[1].strip()
                    break

    # ---- Read booking info from rooms.txt ----
    with open(booking_file) as file:
        for line in file:
            BookingID, Guest_name, CheckinDate, Checkoutdate, Status, total_amount, pax, mattress_preference, view_preference = line.strip().split("|")
            if BookingID == booking_id:
                booking_data = {
                    "GuestName": Guest_name,
                    "CheckInDate": CheckinDate,
                    "CheckOutDate": Checkoutdate,
                    "Status": Status,
                    "TotalAmount": total_amount
                }
                break

    # ---- Read payment info from payment_record.txt ----
    with open(payment_file) as file:
        for line in file:
            BookingID, RoomName, nights, price, total, method = line.strip().split(",")
            if BookingID == booking_id:
                payment_data = {
                    "RoomName": RoomName,
                    "PricePerNight": price,
                    "Nights": nights
                }
                break
    if RoomID is None:
        print("Room ID not found for this booking.")
        return

    if booking_data is None or payment_data is None:
        print("Booking ID not found.")
        return
    print(f"""
    -------------------------------------------------------
                ROOM BOOKING RECEIPT
    -------------------------------------------------------

    Booking ID      : {booking_id}
    Guest Name      : {booking_data['GuestName']}
    Room Name       : {payment_data['RoomName']}
    Price Per Night : {payment_data['PricePerNight']}
    Room ID         : {RoomID}
    Check-In Date   : {booking_data['CheckInDate']}
    Check-Out Date  : {booking_data['CheckOutDate']}
    Total Nights    : {payment_data['Nights']}
    Total Amount    : RM {booking_data['TotalAmount']}
    Payment Status  : {booking_data['Status']}
    Receipt Date    : {receipt_date}
    -------------------------------------------------------
            THANK YOU FOR YOUR BOOKING!
    -------------------------------------------------------

    """)
    
def main_accountant():
    while True:
        menu()
        menu_choice=input("Please  select only one service(1-5): ")
        if menu_choice=='1':
            part1()
        elif menu_choice=='2':
            part2()
        elif menu_choice=='3':
            part3()
        elif menu_choice=='4':
            part4()
        elif menu_choice=='5':
            break