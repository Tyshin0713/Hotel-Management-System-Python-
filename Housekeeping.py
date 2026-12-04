def menu():
    print("=========================\n")
    print("\t1. Update Room Cleaning Status")
    print("\t2. Update Maintenance Issues")
    print("\t3. View daily cleaning status")
    print("\t4. Exit")
    print("=========================\n")

def main_housekeeping():
    while True:
        menu()
        option_menu=input("Select one service only (1-4): ")

        while option_menu=="1":
            print("\t1. Add")
            print("\t2. Update")
            print("\t3. Exit")

            clean_option=input("Select one service only(1-3): ")

            if clean_option=="1":
                RoomID=input("Enter the Room ID: ")
                status=input("Enter the status of the room (Clean/ Dirty/ In Progress): ")
                Date=input("Enter the check-in date of next customer (\"-\" if no booking): ")
                Mattress_preference=input("Enter the Mattress_preference of customer: ")

                with open("cleaning_status.txt","a") as file:
                    file.write(f"Room ID={RoomID}\n")
                    file.write(f"Status={status}\n")
                    file.write(f"Date={Date}\n")
                    file.write(f"Mattress preference={Mattress_preference}\n")
                    file.write("=========================\n")

            elif clean_option=="2":
                new_roomID=input("Enter the RoomID that you would like to update: ")

                print("Update:")
                print("\t1. Status")
                print("\t2. Mattress preference")

                update=input("Enter the data that you would like to update (1-2)")
                
                if update=="1":
                    new_cleaning_status=input("Enter the updated status: ")
                    field="Room Status"

                elif update=="2":
                    new_mattress_preference=input("Enter the updated mattress preference: ")
                    field="Room Mattress"

                with open("cleaning_status.txt","r") as file:
                    lists=file.readlines()

                with open("cleaning_status.txt","w") as file:
                    i=0
                    while i<len(lists):
                        if lists[i].strip()==f"Room ID={new_roomID}":
                            file.write(lists[i])
                            i=i+1

                            room_status=lists[i]
                            room_date=lists[i+1]
                            room_mattress=lists[i+2]

                            if field=="Room Status":
                                file.write(f"Status={new_cleaning_status}\n")
                                file.write(room_date)
                                file.write(room_mattress)
                                file.write("=========================\n")

                            elif field=="Room Mattress":
                                file.write(room_status)
                                file.write(room_date)
                                file.write(f"Mattress preference={new_mattress_preference}\n")
                                file.write("=========================\n")

                            i=i+4
                        else:
                            file.write(lists[i])
                            i=i+1

                print("Succesfully updated!")
            elif clean_option=="3":
                break

            elif clean_option not in ["1","2","3"]:
                print("Invalid number")
                continue
        
        while option_menu=="2":
            print("\t1. ADD")
            print("\t2. UPDATE")
            print("\t3. EXIT")

            maintenance_option=input("Select one service only(1-3): ")

            if maintenance_option=="1":
                maintenance_roomID=input("Enter the Room ID: ")
                issue=input("Enter the issue: ")
                status=input("Enter the status (No Issues/ Reported/ Under Repair/ Completed): ")
                date_reported=input("Enter the date reported: ")

                with open("maintenance.txt","a") as file:
                    file.write(f"Room ID={maintenance_roomID}\n")
                    file.write(f"Issue={issue}\n")
                    file.write(f"Status={status}\n")
                    file.write(f"Date Reported={date_reported}\n")
                    file.write("=============================\n")

            elif maintenance_option=="2":
                room_ID=input("Enter the Room ID that you would like to update: ")
                new_status=input("Enter the updated status: ")

                with open("maintenance.txt","r") as file:
                    line=file.readlines()

                with open("maintenance.txt","w") as file:
                    i=0
                    while i<len(line):
                        if line[i].strip()==f"Room ID={room_ID}":
                            file.write(line[i])
                            file.write(line[i+1])
                            file.write(f"Status={new_status}\n")
                            file.write(line[i+3])
                            file.write(line[i+4])
                            i=i+5

                        else:
                            file.write(line[i])
                            i=i+1
            
            elif maintenance_option=="3":
                break

            elif maintenance_option not in ["1","2","3"]:
                print("Invalid number")
                continue


        if option_menu=="3":
            with open("cleaning_status.txt","r") as file:
                content=file.read()
                print(content)

        elif option_menu=="4":
            print("Thank You for using this system!")
            break

        elif option_menu not in ["1","2","3","4"]:
            print("Invalid number")
            continue