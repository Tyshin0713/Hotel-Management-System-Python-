from Manager import main_manager
from Receptionist import main_receptionist
from accountant import main_accountant
from Housekeeping import main_housekeeping
from guest import main_guest


manager_id = "manager.id"
manager_pass = "manager.pass"
receptionist_id = "receptionist.id"
receptionist_pass = "receptionist.pass"
accountant_id = "accountant.id"
accountant_pass = "accountant.pass"
housekeeping_id = "housekeeping.id"
housekeeping_pass = "housekeeping.pass"


def menu():
    print("""                                                                 
                                                                    
██     ▄████▄ ██     ▄████▄   ██  ██ ▄████▄ ██████ ██████ ██     
██     ██  ██ ██     ██▄▄██   ██████ ██  ██   ██   ██▄▄   ██     
██████ ▀████▀ ██████ ██  ██   ██  ██ ▀████▀   ██   ██▄▄▄▄ ██████ 
                                                                    """)
    while True:
        try:
            role = int(input("""1. Manager
2. Receptionist
3. Accountant
4. Housekeeping
5. Guest
6. Exit
Select a role: """))
            
        except:
            print("\nEnter from 1 to 6 only!\n")
            continue
        
        return role


def login(role):
    print("""                                                                           
                                                                        
▄▄▄▄  ▄▄    ▄▄▄▄▄  ▄▄▄   ▄▄▄▄ ▄▄▄▄▄   ▄▄     ▄▄▄   ▄▄▄▄ ▄▄ ▄▄  ▄▄       
██▄█▀ ██    ██▄▄  ██▀██ ███▄▄ ██▄▄    ██    ██▀██ ██ ▄▄ ██ ███▄██       
██    ██▄▄▄ ██▄▄▄ ██▀██ ▄▄██▀ ██▄▄▄   ██▄▄▄ ▀███▀ ▀███▀ ██ ██ ▀██ ▄ ▄ ▄ 
                                                                        """)
    
    while True:
        valid = False
        
        if role == 1:
            id = input("Enter ID: ")
            password = input("Enter Password: ")
            if id == manager_id and password == manager_pass:
                valid
                print("""                                                                                                 
                                                                                              ▄▄ 
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄   ▄▄   ▄▄  ▄▄▄  ▄▄  ▄▄  ▄▄▄   ▄▄▄▄ ▄▄▄▄▄ ▄▄▄▄   ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄    ██▀▄▀██ ██▀██ ███▄██ ██▀██ ██ ▄▄ ██▄▄  ██▄█▄  ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄   ██   ██ ██▀██ ██ ▀██ ██▀██ ▀███▀ ██▄▄▄ ██ ██  ▄▄ 
                                                                                                 """)
                break
            else:
                not valid
                

        elif role == 2:
            id = input("Enter ID: ")
            password = input("Enter Password: ")
            if id == receptionist_id and password == receptionist_pass:
                valid 
                print("""                                                                                                                                                    
                                                                                                                     ▄▄ 
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄   ▄▄▄▄  ▄▄▄▄▄  ▄▄▄▄ ▄▄▄▄▄ ▄▄▄▄ ▄▄▄▄▄▄ ▄▄  ▄▄▄  ▄▄  ▄▄ ▄▄  ▄▄▄▄ ▄▄▄▄▄▄  ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄    ██▄█▄ ██▄▄  ██▀▀▀ ██▄▄  ██▄█▀  ██   ██ ██▀██ ███▄██ ██ ███▄▄   ██    ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄   ██ ██ ██▄▄▄ ▀████ ██▄▄▄ ██     ██   ██ ▀███▀ ██ ▀██ ██ ▄▄██▀   ██    ▄▄ 
                                                                                                                        """)
                break
            else:
                not valid
                

        elif role == 3:
            id = input("Enter ID: ")
            password = input("Enter Password: ")
            if id == accountant_id and password == accountant_pass:
                valid 
                print("""                                                                                                                    
                                                                                                                ▄▄ 
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄    ▄▄▄   ▄▄▄▄  ▄▄▄▄  ▄▄▄  ▄▄ ▄▄ ▄▄  ▄▄ ▄▄▄▄▄▄ ▄▄▄  ▄▄  ▄▄ ▄▄▄▄▄▄  ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄    ██▀██ ██▀▀▀ ██▀▀▀ ██▀██ ██ ██ ███▄██   ██  ██▀██ ███▄██   ██    ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄   ██▀██ ▀████ ▀████ ▀███▀ ▀███▀ ██ ▀██   ██  ██▀██ ██ ▀██   ██    ▄▄ 
                                                                                                                   """)
                break
            else:
                not valid
                

        elif role == 4:
            id = input("Enter ID: ")
            password = input("Enter Password: ")
            if id == housekeeping_id and password == housekeeping_pass:
                valid 
                print("""                                                                                                                                      
                                                                                                                       ▄▄ 
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄   ▄▄ ▄▄  ▄▄▄  ▄▄ ▄▄  ▄▄▄▄ ▄▄▄▄▄ ▄▄ ▄▄ ▄▄▄▄▄ ▄▄▄▄▄ ▄▄▄▄  ▄▄ ▄▄  ▄▄  ▄▄▄▄  ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄    ██▄██ ██▀██ ██ ██ ███▄▄ ██▄▄  ██▄█▀ ██▄▄  ██▄▄  ██▄█▀ ██ ███▄██ ██ ▄▄  ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄   ██ ██ ▀███▀ ▀███▀ ▄▄██▀ ██▄▄▄ ██ ██ ██▄▄▄ ██▄▄▄ ██    ██ ██ ▀██ ▀███▀  ▄▄ 
                                                                                                                          """)
                break
            else:
                not valid
                

        print("""                                                                                                    
                                                                                                 ▄▄ 
▄▄▄▄  ▄▄    ▄▄▄▄▄  ▄▄▄   ▄▄▄▄ ▄▄▄▄▄   ▄▄     ▄▄▄   ▄▄▄▄ ▄▄ ▄▄  ▄▄    ▄▄▄   ▄▄▄▄  ▄▄▄  ▄▄ ▄▄  ▄▄  ██ 
██▄█▀ ██    ██▄▄  ██▀██ ███▄▄ ██▄▄    ██    ██▀██ ██ ▄▄ ██ ███▄██   ██▀██ ██ ▄▄ ██▀██ ██ ███▄██  ██ 
██    ██▄▄▄ ██▄▄▄ ██▀██ ▄▄██▀ ██▄▄▄   ██▄▄▄ ▀███▀ ▀███▀ ██ ██ ▀██   ██▀██ ▀███▀ ██▀██ ██ ██ ▀██  ▄▄ 
                                                                                                    """)
        
 
def main():
    while True:
        try:
            role = menu()
            if role == 1:
                login(role)
                main_manager()
            elif role == 2:
                login(role)
                main_receptionist()
            elif role == 3:
                login(role)
                main_accountant()
            elif role == 4:
                login(role)
                main_housekeeping()
            elif role == 5:
                print("""                                                                                                  
                                                                                ▄▄ 
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄    ▄▄▄▄ ▄▄ ▄▄ ▄▄▄▄▄  ▄▄▄▄ ▄▄▄▄▄▄  ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄    ██ ▄▄ ██ ██ ██▄▄  ███▄▄   ██    ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄   ▀███▀ ▀███▀ ██▄▄▄ ▄▄██▀   ██    ▄▄ 
                                                                                   """)
                main_guest()

            elif role == 6:
                print("""                                                                                                                                                                                                                                                                                  
                                                                                                                                                        
▄▄   ▄▄ ▄▄▄▄▄ ▄▄     ▄▄▄▄  ▄▄▄  ▄▄   ▄▄ ▄▄▄▄▄   ▄▄▄▄▄▄ ▄▄▄    ▄▄ ▄▄ ▄▄  ▄▄▄▄ ▄▄ ▄▄▄▄▄▄   ▄▄     ▄▄▄  ▄▄     ▄▄▄     ▄▄▄   ▄▄▄▄  ▄▄▄  ▄▄ ▄▄  ▄▄  ██ 
██ ▄ ██ ██▄▄  ██    ██▀▀▀ ██▀██ ██▀▄▀██ ██▄▄      ██  ██▀██   ██▄██ ██ ███▄▄ ██   ██     ██    ██▀██ ██    ██▀██   ██▀██ ██ ▄▄ ██▀██ ██ ███▄██  ██ 
 ▀█▀█▀  ██▄▄▄ ██▄▄▄ ▀████ ▀███▀ ██   ██ ██▄▄▄     ██  ▀███▀    ▀█▀  ██ ▄▄██▀ ██   ██     ██▄▄▄ ▀███▀ ██▄▄▄ ██▀██   ██▀██ ▀███▀ ██▀██ ██ ██ ▀██  ▄▄ 
                                                                                                                                                   
                """)
                return

            else:
                print("Select from 1 to 6 only!")
                continue
            
        except:
            print("""                                                                                                                                
                               ▄▄                                                                                           ▄▄ 
▄▄▄▄▄ ▄▄▄▄  ▄▄▄▄   ▄▄▄  ▄▄▄▄   ██   ▄▄▄▄  ▄▄    ▄▄▄▄▄  ▄▄▄   ▄▄▄▄ ▄▄▄▄▄   ▄▄▄▄▄▄ ▄▄▄▄  ▄▄ ▄▄    ▄▄▄   ▄▄▄▄  ▄▄▄  ▄▄ ▄▄  ▄▄  ██ 
██▄▄  ██▄█▄ ██▄█▄ ██▀██ ██▄█▄  ██   ██▄█▀ ██    ██▄▄  ██▀██ ███▄▄ ██▄▄      ██   ██▄█▄ ▀███▀   ██▀██ ██ ▄▄ ██▀██ ██ ███▄██  ██ 
██▄▄▄ ██ ██ ██ ██ ▀███▀ ██ ██  ▄▄   ██    ██▄▄▄ ██▄▄▄ ██▀██ ▄▄██▀ ██▄▄▄     ██   ██ ██   █     ██▀██ ▀███▀ ██▀██ ██ ██ ▀██  ▄▄ 
                                                                                                                               """)
            continue


main()