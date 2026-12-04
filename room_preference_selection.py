import os

script_dir = os.path.dirname(os.path.abspath(__file__))
ROOMS_FILE_PATH = os.path.join(script_dir, 'rooms.txt')

# Initialize rooms2.txt if it doesn't exist
if not os.path.exists(ROOMS_FILE_PATH):
    print(f"Creating new file at: {ROOMS_FILE_PATH}")
    with open(ROOMS_FILE_PATH, 'w') as file:
        file.write("# Room Preferences Storage\n")
        file.write("# Format: PreferenceType|PreferenceValue\n")
        file.write("\n")
else:
    print(f"Found existing file at: {ROOMS_FILE_PATH}")

MAX_PREFERENCES = 1

mattress_options = ["pocket spring", "memory foam", "latex", "hybrid"]
view_options = ["sea view", "city view", "garden view", "mountain view"]

def menu():
    """Display main menu"""
    print("\n" + "="*41)
    print("        ROOM PREFERENCE SYSTEM")
    print("="*41)
    print("1. View Available Preferences")
    print("2. Select Room Preference")
    print("3. Update Preference")
    print("4. Remove Preference")
    print("5. View Current Preference")
    print("6. Exit")
    print("="*41)

def read_preferences():
    """Read preference from file - FIXED VERSION"""
    try:
        if not os.path.exists(ROOMS_FILE_PATH):
            return []
            
        with open(ROOMS_FILE_PATH, "r") as file:
            lines = file.readlines()
            preferences = []
            
            for line in lines:
                line = line.strip()
                # Skip empty lines and comments
                if line and not line.startswith("#"):
                    if "|" in line:
                        parts = line.split("|")
                        if len(parts) >= 2:
                            pref_type = parts[0].strip()
                            pref_value = parts[1].strip()
                            # Only add valid preferences
                            if pref_type in ["Mattress", "View"] and pref_value:
                                preferences.append([pref_type, pref_value])
            
            return preferences
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def write_preferences(preferences):
    """Save preference to file - FIXED to handle empty preferences"""
    try:
        with open(ROOMS_FILE_PATH, "w") as file:
            # Write header
            file.write("# Room Preferences Storage\n")
            file.write("# Format: PreferenceType|PreferenceValue\n")
            
            # Only write if we have preferences
            if preferences:
                for pref in preferences:
                    if pref and len(pref) >= 2:
                        file.write(f"{pref[0]}|{pref[1]}\n")
            else:
                # Write empty line if no preferences
                file.write("\n")
                
        print(" Preferences saved successfully!")
        return True
    except Exception as e:
        print(f" Error saving preferences: {e}")
        return False

def show_preferences():
    """Display current preference"""
    preferences = read_preferences()

    if not preferences:
        print("\n" + "-"*30)
        print("Current Preference: NONE")
        print("-"*30)
        print("No preferences set yet.")
        print("Use option 2 to add a preference.")
    else:
        print("\n" + "="*30)
        print("     CURRENT PREFERENCE")
        print("="*30)
        for i, pref in enumerate(preferences, 1):
            print(f"Type: {pref[0]}")
            print(f"Selection: {pref[1]}")
            if i < len(preferences):
                print("-"*20)

def display_options(options, option_type):
    """Display available options with numbers"""
    print(f"\n{'='*40}")
    print(f"  AVAILABLE {option_type.upper()} OPTIONS")
    print('='*40)
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    print('='*40)

def add_preference():
    """Add a new preference"""
    preferences = read_preferences()
    
    # Check if already have max preferences
    if len(preferences) >= MAX_PREFERENCES:
        print(f"\n Maximum limit reached! (Max: {MAX_PREFERENCES})")
        print("Please remove or update existing preference.")
        show_preferences()
        return
    
    print("\n" + "="*40)
    print("      SELECT PREFERENCE TYPE")
    print("="*40)
    print("1. Mattress Type")
    print("2. View Type")
    print("="*40)
    
    choice = input("Enter type number (1-2): ").strip()

    if choice == "1":
        options = mattress_options
        pref_type = "Mattress"
    elif choice == "2":
        options = view_options
        pref_type = "View"
    else:
        print(" Invalid choice. Returning to menu...")
        return

    # Display options
    display_options(options, pref_type)
    
    try:
        sel = int(input(f"Select {pref_type} option (1-{len(options)}): ")) - 1
        if 0 <= sel < len(options):
            selected_option = options[sel]
            
            # Confirm selection
            print(f"\nSelected: {selected_option}")
            confirm = input("Confirm selection? (y/n): ").strip().lower()
            
            if confirm == 'y':
                # Add new preference
                preferences.append([pref_type, selected_option])
                
                if write_preferences(preferences):
                    print(f" {pref_type} preference '{selected_option}' saved!")
                else:
                    print(" Failed to save preference.")
            else:
                print("Selection cancelled.")
        else:
            print(f" Please enter a number between 1 and {len(options)}")
            
    except ValueError:
        print(" Please enter a valid number.")
    except Exception as e:
        print(f" Error: {e}")

def update_preference():
    """Update existing preference - FIXED with error handling"""
    preferences = read_preferences()

    # FIX: Check if preferences list is empty
    if not preferences:
        print("\n No preference to update.")
        print("Please add a preference first using option 2.")
        return

    # FIX: Safely access the preference
    try:
        pref_type = preferences[0][0]
        current_value = preferences[0][1]
    except IndexError:
        print("\n  Error: Invalid preference format in file.")
        print("Please remove and re-add your preference.")
        return
    
    print(f"\n{'='*40}")
    print(f"      UPDATE {pref_type.upper()}")
    print('='*40)
    print(f"Current: {current_value}")
    print('='*40)

    # Get available options based on type
    if pref_type == "Mattress":
        options = mattress_options
    else:
        options = view_options

    # Display options
    display_options(options, pref_type)
    
    try:
        sel = int(input(f"Select new {pref_type.lower()} option (1-{len(options)}): ")) - 1
        if 0 <= sel < len(options):
            new_value = options[sel]
            
            if new_value == current_value:
                print(" New selection is the same as current.")
                return
            
            # Confirm update
            print(f"\nChange from '{current_value}' to '{new_value}'")
            confirm = input("Confirm update? (y/n): ").strip().lower()
            
            if confirm == 'y':
                preferences[0][1] = new_value
                
                if write_preferences(preferences):
                    print(f" {pref_type} preference updated successfully!")
                else:
                    print(" Failed to update preference.")
            else:
                print(" Update cancelled.")
        else:
            print(f" Please enter a number between 1 and {len(options)}")
            
    except ValueError:
        print(" Please enter a valid number.")

def remove_preference():
    """Remove existing preference - FIXED"""
    preferences = read_preferences()

    if not preferences:
        print("\n No preference to remove.")
        return
    
    try:
        current_type = preferences[0][0]
        current_value = preferences[0][1]
    except IndexError:
        print("\n  Error: Invalid preference format in file.")
        return
    
    print(f"\n{'='*40}")
    print("      REMOVE PREFERENCE")
    print('='*40)
    print(f"Current: {current_type} - {current_value}")
    print('='*40)
    
    confirm = input("Are you sure you want to remove this preference? (y/n): ").strip().lower()
    
    if confirm == 'y':
        # Clear all preferences
        preferences.clear()
        
        if write_preferences(preferences):
            print(" Preference removed successfully!")
        else:
            print(" Failed to remove preference.")
    else:
        print(" Removal cancelled.")

def view_available_preferences():
    """Display all available preference options"""
    print("\n" + "="*50)
    print("         AVAILABLE PREFERENCES")
    print("="*50)
    
    print("\n" + "-"*25)
    print("   MATTRESS TYPES")
    print("-"*25)
    for i, mattress in enumerate(mattress_options, 1):
        print(f"  {i}. {mattress}")
    
    print("\n" + "-"*25)
    print("     VIEW TYPES")
    print("-"*25)
    for i, view in enumerate(view_options, 1):
        print(f"  {i}. {view}")
    
    print("\n" + "-"*50)
    print(f"Note: Maximum {MAX_PREFERENCES} preference(s) allowed")
    print("="*50)

def main():
    """Main program loop"""
    print(f"File location: {ROOMS_FILE_PATH}")
    
    while True:
        menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            view_available_preferences()

        elif choice == "2":
            add_preference()

        elif choice == "3":
            update_preference()

        elif choice == "4":
            remove_preference()

        elif choice == "5":
            show_preferences()

        elif choice == "6":
            print("\n" + "="*40)
            print("     Thank you for using the system!")
            print("="*40)
            break

        else:
            print(" Invalid option. Please enter 1-6.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()