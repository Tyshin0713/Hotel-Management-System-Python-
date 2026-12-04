guest_database = "guest_information.txt"
reserve_database = "rooms.txt"
payment_database = "payment_record.txt"
room_database = "rooms_record.txt"
booking_database = "booking_record.txt"


def read_reserve_data():
    reserve_data = [] # open a list for booking data
    payment_data = []

    try:
        with open(payment_database,"r") as file:
            for line in file:
                payment_data.append(line.strip().split(","))
    
    except:
        print("Payment database does not exist!")

    try:
        with open(reserve_database, "r") as file:
            lines = file.readlines()

            headers = lines[0].strip().split("|")  # first row = column names

            for line in lines[1:]:  # skip header
                values = line.strip().split("|")
                reserved = {}

                for i in range(len(headers)):
                    reserved[headers[i]] = values[i] # assign values with header
                
                for i in payment_data:
                    if reserved["Booking_id"] in i:
                        reserve_data.append(reserved)

    except:
        print("Reserve database does not exist!")
    
    return payment_data,reserve_data


def read_room_record():
    room_data = [] # open an empty list for data
    try:
        with open(room_database,"r") as file: # read file
            for line in file:
                room_data.append(line.strip())
                # section = line.strip().split("=") # split header with data
                # guest_data.append(section[1]) # take only data
    except:
        print("room database is Not Exists!")
    return room_data


def read_room_booked():
    booked_data = [] # open an empty list for data
    try:
        with open(booking_database,"r") as file: # read file
            for line in file:
                booked_data.append(line.strip())
                
    except:
        print("Booking database is Not Exists!")
    return booked_data


def write_room_booked(booked_data):
    try:
        with open(booking_database,"w") as file:
            for data in booked_data:
                file.write(data+"\n")
    except:
        print("Booking database is Not Updating!")


def append_room_assignment(room_id,checkin,checkout,booking_id):
    with open(booking_database,"a") as file: # append new data
        gap = "-------------------------"
        file.write(f"Room Booked={room_id}\nCheck-in Date={checkin}\nCheck-out Date={checkout}\nStatus=booked\nBooking ID={booking_id}\n{gap}\n") # insert new data
        print(f"{booking_id} Booking Successfull !\n")



def cancel_booking(booked_data,booking_id):
    for line in range(len(booked_data)):
        if booked_data[line] == f"Booking ID={booking_id}":
            del booked_data[line-4:line+2]
            break

    write_room_booked(booked_data)
    print("\nCancelled Booking !")



def late_checkout_calculator(date,time,checkout_date,room_id):
    price_per_hour = 30
    room_data = read_room_record()
    for line in range(len(room_data)):
        if f"Room ID={room_id}" == room_data[line]:
            daily_price = int(room_data[line+2].split("=Rm")[1])
            print(f"Daily Price = RM{daily_price}")
            break
    checkout_time = 1200
    if date == checkout_date and time > 1200:
        
        late_checkout_fees = int((time-checkout_time+99)//100)*price_per_hour # +99 so that 1 minute extend is also charged for 1 hour, // to round down 0.99 to 0
        print(f"Total Late Check-out Fees = RM{late_checkout_fees}")
    elif date > checkout_date:
        late_checkout_fees = int((date-checkout_date)*daily_price)
        print(f"Total Late Check-out Fees = RM{late_checkout_fees}")
    
    return late_checkout_fees



def update_room_status():
    booked_data = read_room_booked()

    while True:
        valid = False
        booking_id = input("\nEnter booking id: ").upper().strip()
        for line in range(len(booked_data)):
            if f"Booking ID={booking_id}" == booked_data[line]:
                valid = True
                room_id = booked_data[line-4].split("=")[1]

                print(f"""\n{booked_data[line-4]}
{booked_data[line-3]}
{booked_data[line-2]}
{booked_data[line-1]}
{booked_data[line]}\n""")
                            
                
                try:
                    print("""1. Check-in
2. Check-out
3. Cancel booking""")
                    status = int(input("Enter room status(1/2/3): "))
                except:
                    print("\nEnter 1/2/3 only!")
                    continue

                if status == 1:
                    booked_data[line-1] = "Status=checked-in"
                    write_room_booked(booked_data)
                    print("\nStatus Updated to Checked-in !")
                    return
                
                elif status == 2:
                    try:
                        date = int(input("\nEnter check-out date (yyyymmdd): ").strip())
                        time = int(input("Enter check-out time in 24h format (eg.2359): ").strip())
                    except:
                        print("Enter numbers only!")
                        continue
                    checkout_date = int(booked_data[line-2].split("=")[1])

                    if (date == checkout_date and time > 1200) or (date > checkout_date):
                        print("\nLate check-out !\n")
                        late_checkout_fees = late_checkout_calculator(date,time,checkout_date,room_id)
                        booked_data[line-1] = f"Status=checked-out(Late check-out fee=RM{late_checkout_fees})"
                        write_room_booked(booked_data)
                        print("\nStatus Updated to Checked-out !")

                    else:
                        booked_data[line-1] = "Status=checked-out"
                        write_room_booked(booked_data)
                        print("\nStatus Updated to Checked-out !")
                    
                    return

                elif status == 3:
                    cancel_booking(booked_data,booking_id)
                    return

                else:
                    print("\nInvalid number!")
                    continue
        
        if valid == False:
            print("\nBooking ID Not Valid !")



def room_check_availability(booked_data,room_id,checkin,checkout):
    available = True
    for booked in range(len(booked_data)): # Check if the room is booked
        if booked_data[booked] == f"Room Booked={room_id}":

            checkin2 = booked_data[booked+1].split("=")[1] # Get checkin date
            checkout2 = booked_data[booked+2].split("=")[1] # Get checkout date
            
            before = checkout<checkin2 # Check if the date is before booked date                   
            after = checkin>checkout2 # Check if the date is after booked date
            
            if not (before or after):
                available = False # The room is not available that date
                return available
            
    return available



def room_assignment():
    payment_data,reserve_data = read_reserve_data()
    room_data = read_room_record()
    booked_data = read_room_booked()

    for i in payment_data:

        for reserve in reserve_data:
            booking_id = reserve["Booking_id"]
            if i[0] == booking_id:
                checkin = reserve["Checkindate"] # Check for date
                checkout = reserve["Checkoutdate"] # Check for date


                assigned = False 
                
                for booked in range(len(booked_data)):
                    if booked_data[booked] == f"Booking ID={booking_id}":
                        assigned = True # To prevent booking that has been assigned to be assign again
                        break


                if assigned == False:

                    preferred_end = None

                    if reserve["view_preference"] == "sea view":
                        preferred_end = "1" # Set room id ends with 1 is room with sea view

                    elif reserve["view_preference"] == "garden view":
                        preferred_end = "5" # Set room id ends with 5 is room with garden view

                    elif reserve["view_preference"] == "near elevator":
                        preferred_end = "3" # Set room id ends with 3 is room near elevator
                    

                    preferred_rooms = [] # Open an empty list for preferred room id 
                    other_rooms = [] # Open an empty list for room id which is the correct room type


                    for index in range(len(room_data)):
                        if f"Room Type={i[1]}" == room_data[index]: # Check for roomid
                            room_id = room_data[index-1].split("=")[1]  # Take only roomid

                            if preferred_end and room_id.endswith(preferred_end):
                                preferred_rooms.append(room_id)

                            else:
                                other_rooms.append(room_id)


                    for room_id in preferred_rooms:
                        available = room_check_availability(booked_data,room_id,checkin,checkout) # Check availability

                        if available:
                            print(f"\n{room_id} is available !")
                            append_room_assignment(room_id,checkin,checkout,booking_id) # Append booking to booking_record
                            booked_data = read_room_booked() # Read the booked data again to prevent duplication of rooms
                            assigned = True
                            break

                        elif not available:
                            print(f"\nPreferred {room_id} is fully booked !")


                    if assigned == False: # To prevent booking that just assigned to preferred room duplicate
                        
                        for room_id in other_rooms:
                            available = room_check_availability(booked_data,room_id,checkin,checkout)

                            if available:
                                print(f"\n{room_id} is available !")
                                append_room_assignment(room_id,checkin,checkout,booking_id) # Append booking to booking_record
                                booked_data = read_room_booked() # Read the booked data again to prevent duplication of rooms
                                assigned = True
                                break

                            elif not available:
                                print(f"{room_id} is fully booked !")

                  

def view_room_availability():
    booked_data = read_room_booked()
    room_data = read_room_record()
    not_available_list = []
    available_list = []

    while True:
        try:
            date = int(input("\nEnter Date(yyyymmdd): "))
        except:
            print("\nEnter numbers only!")
            continue

        for booked in range(len(booked_data)): # Check if the room is booked

            if booked_data[booked].startswith("Check-in Date="): # Only checkin line
                checkin = int(booked_data[booked].split("=")[1])
                checkout = int(booked_data[booked+1].split("=")[1])

                
                before = (date<checkin) and (date<checkout) # Check if the date is before booked date                   
                after = (date>checkin) and (date>checkout)  # Check if the date is after booked date
                
                if not (before or after):
                    not_available_list.append(booked_data[booked-1].split("=")[1])


        for room in range(len(room_data)):
            if room_data[room].startswith("Room ID="):
                room_id = room_data[room].split("=")[1]

                if room_id not in not_available_list:
                    available_list.append(room_data[room].split("=")[1])
        
        print(f"\nNot available: {not_available_list}")
        print(f"\nAvailable: {available_list}")
        break
                


def read_guest_data():
    guest_data = [] # open an empty list for data
    try:
        with open(guest_database,"r") as file: # read file
            for line in file:
                guest_data.append(line.strip())
                # section = line.strip().split("=") # split header with data
                # guest_data.append(section[1]) # take only data
    except:
        print("Guest database is Not Exists!")

    return guest_data


def write_guest_data(guest_data):
    with open(guest_database,"w") as file:
        for data in guest_data:
            file.write(data+"\n")


def add_guest_data():
    room_data = read_room_record()
    guests = read_guest_data() # reads file
    valid = False

    while True:
        guest_registered = False

        try:
            guest_id = input("\nEnter guest (NRIC/PASSPORT) number: ").upper().strip()
            guest_name = input("Enter guest name: ").upper().strip()
            guest_gender = input("Enter guest gender: ").upper().strip()
            guest_room = int(input("Enter guest room ID: "))

        except:
            print("\nInvalid Input !\n")

        for guest in guests:
            if f"Guest ID={guest_id}" == guest:
                guest_registered = True
                print("\nGuest already registered!") # check if guest already registered
                continue
        
        if guest_registered == False:
            for room in room_data:
                if f"Room ID={guest_room}" == room: # Check if room is valid
                    valid = True

            if valid == True:
                with open(guest_database,"a") as file: # append new data
                    gap = "-------------------------"
                    file.write(f"Guest ID={guest_id}\nGuest Name={guest_name}\nGuest Gender={guest_gender}\nGuest Room={guest_room}\n{gap}\n") # insert new data
                    print("\nRegister Successfull !")
                    break

            if valid == False:
                print("\nInvalid Room ID !")
                continue
        


def update_guest_data():
    while True:
        guest_id = input("Enter guest (NRIC/PASSPORT) number: ").upper().strip()
        line = 0 # add variable for counting lines
        guest_exist = False

        guests = read_guest_data() # fetch data in file

        for guest in guests:
            if f"Guest ID={guest_id}" == guest: # find guest id from file
                update_line = line
                # print(guests[line:line+4]) # print guest data
                guest_exist = True # add variable to record guest data is found
            line+=1
        
        if not guest_exist:
            print("\nGuest is Not Registered!\n")

        elif guest_exist:
            print(f"""\n1. {guests[update_line]}
2. {guests[update_line+1]}
3. {guests[update_line+2]}
4. {guests[update_line+3]}""")
            
            try:
                update_selection = int(input("\nSelect from 1 to 4: "))
                if update_selection == 1:
                    update_data = input("Enter new Guest ID: ").upper().strip()
                    guests[update_line] = f"Guest ID={update_data}"

                elif update_selection == 2:
                    update_data = input("Enter new Guest Name: ").upper().strip()
                    guests[update_line+1] = f"Guest Name={update_data}"

                elif update_selection == 3:
                    update_data = input("Enter new Guest Gender: ").upper().strip()
                    guests[update_line+2] = f"Guest Gender={update_data}"

                elif update_selection == 4:
                    update_data = int(input("Enter new Guest Room: "))
                    guests[update_line+3] = f"Guest Room={update_data}"

                else:
                    print("\nPlease select from 1 to 4 only!\n")
                    continue

            except:
                print("\nEnter number only!\n")
                continue

            write_guest_data(guests)
            break



def main_receptionist():

    while True:
        print("""\n-------------------------
1. Manage Guest Information
2. Update Room Assignment
3. Update Room Status
4. Room Availability List
5. Exit""")
        
        try:
            choice = int(input("Select an area(1 to 5): "))

            if choice == 1:
                while True:
                    print("""\n-------------------------
1. Register guest information
2. Update guest information
3. Exit""")
                    choice_guest_info = int(input("\nSelect from 1 to 3: "))

                    if choice_guest_info == 1:
                        add_guest_data()
                    elif choice_guest_info == 2:
                        update_guest_data()
                    elif choice_guest_info == 3:
                        print("""-------------------------""")
                        break
                    else:
                        print("\nInvalid number!")

            elif choice == 2:
                room_assignment()
                print("\nRoom Assignment Successfull !")
            
            elif choice == 3:
                update_room_status()

            elif choice == 4:
                view_room_availability()

            elif choice == 5:
                print("""\nThank you!
-------------------------""")
                break
            
            else:
                print("\nInvalid number!")

        except:
            print("\nError! Please enter a number!")



# main_receptionist()