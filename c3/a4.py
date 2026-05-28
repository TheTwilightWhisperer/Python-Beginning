import os
import json
import ast

def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_user_input():
    """Get contact information from user"""
    print("\n--- Enter Contact Information ---")
    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    address = input("Address: ").strip()
    city = input("City: ").strip()
    state = input("State: ").strip()
    zip_code = input("ZIP Code: ").strip()
    
    return {
        'first_name': first_name,
        'last_name': last_name,
        'address': address,
        'city': city,
        'state': state,
        'zip': zip_code
    }

def convert_to_format(data, format_type):
    """Convert data dictionary to specified format"""
    if format_type == 'list':
        return [data['first_name'], data['last_name'], data['address'], 
                data['city'], data['state'], data['zip']]
    elif format_type == 'tuple':
        return (data['first_name'], data['last_name'], data['address'], 
                data['city'], data['state'], data['zip'])
    elif format_type == 'dictionary':
        return data.copy()
    elif format_type == 'set':
        return set(data.values())
    else:
        raise ValueError("Invalid format type")

def parse_from_format(formatted_data, format_type, original_keys):
    """Parse data from storage format back to dictionary"""
    if format_type == 'list':
        return dict(zip(original_keys, formatted_data))
    elif format_type == 'tuple':
        return dict(zip(original_keys, formatted_data))
    elif format_type == 'dictionary':
        return formatted_data
    elif format_type == 'set':
        # Sets are unordered, but we'll try to reconstruct
        data_list = list(formatted_data)
        if len(data_list) == 6:
            return dict(zip(original_keys, data_list))
        else:
            raise ValueError("Set doesn't contain exactly 6 elements")
    else:
        raise ValueError("Invalid format type")

def save_to_file(data, filename, mode):
    """Save data to file with specified mode (overwrite or append)"""
    if mode == 'overwrite':
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    elif mode == 'append':
        existing_data = []
        if os.path.exists(filename):
            try:
                with open(filename, 'r') as f:
                    existing_data = json.load(f)
                    if not isinstance(existing_data, list):
                        existing_data = [existing_data]
            except:
                existing_data = []
        
        existing_data.append(data)
        with open(filename, 'w') as f:
            json.dump(existing_data, f, indent=2)
    print(f"Data saved to {filename}")

def read_from_file(filename):
    """Read data from file and return it"""
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found!")
        return None
    
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
        print(f"Successfully read data from {filename}")
        return data
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def main():
    current_data = None
    current_format = None
    
    while True:
        print("\n" + "="*50)
        print("CONTACT MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Input new contact data")
        print("2. Save current data to file")
        print("3. Read data from file")
        print("4. Clear current data")
        print("5. Display current data")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            # Input new contact data
            contact_data = get_user_input()
            
            print("\nSelect storage format:")
            print("1. List")
            print("2. Tuple")
            print("3. Dictionary")
            print("4. Set")
            
            format_choice = input("Enter format choice (1-4): ").strip()
            
            format_map = {'1': 'list', '2': 'tuple', '3': 'dictionary', '4': 'set'}
            if format_choice not in format_map:
                print("Invalid format choice!")
                continue
            
            selected_format = format_map[format_choice]
            current_data = convert_to_format(contact_data, selected_format)
            current_format = selected_format
            
            print(f"\nData stored as {selected_format}:")
            print(current_data)
            
        elif choice == '2':
            # Save current data to file
            if current_data is None:
                print("No data to save. Please input data first (option 1).")
                continue
            
            filename = input("Enter filename to save to (e.g., contacts.json): ").strip()
            if not filename:
                print("Invalid filename!")
                continue
            
            print("\nSave options:")
            print("1. Override (replace file if exists)")
            print("2. Concatenate (append to existing file)")
            
            save_choice = input("Enter choice (1-2): ").strip()
            
            if save_choice == '1':
                save_to_file(current_data, filename, 'overwrite')
            elif save_choice == '2':
                save_to_file(current_data, filename, 'append')
            else:
                print("Invalid choice!")
                continue
            
        elif choice == '3':
            # Read data from file
            filename = input("Enter filename to read from: ").strip()
            if not filename:
                print("Invalid filename!")
                continue
            
            file_data = read_from_file(filename)
            if file_data is None:
                continue
            
            print("\nSelect format to store the read data:")
            print("1. List")
            print("2. Tuple")
            print("3. Dictionary")
            print("4. Set")
            
            format_choice = input("Enter format choice (1-4): ").strip()
            
            format_map = {'1': 'list', '2': 'tuple', '3': 'dictionary', '4': 'set'}
            if format_choice not in format_map:
                print("Invalid format choice!")
                continue
            
            target_format = format_map[format_choice]
            original_keys = ['first_name', 'last_name', 'address', 'city', 'state', 'zip']
            
            try:
                # Handle both single contact and multiple contacts
                if isinstance(file_data, list):
                    print(f"File contains {len(file_data)} contact(s). Showing first one:")
                    parsed_data = parse_from_format(file_data[0], 
                                                   'dictionary' if isinstance(file_data[0], dict) else target_format,
                                                   original_keys)
                    current_data = convert_to_format(parsed_data, target_format)
                else:
                    parsed_data = parse_from_format(file_data, 
                                                   'dictionary' if isinstance(file_data, dict) else target_format,
                                                   original_keys)
                    current_data = convert_to_format(parsed_data, target_format)
                
                current_format = target_format
                print(f"\nData stored as {current_format}:")
                print(current_data)
                
            except Exception as e:
                print(f"Error converting data: {e}")
                print("Note: Complex or multi-contact files may need special handling.")
            
        elif choice == '4':
            # Clear current data
            if current_data is not None:
                confirm = input("Are you sure you want to clear current data? (y/n): ").strip().lower()
                if confirm == 'y':
                    current_data = None
                    current_format = None
                    print("Current data cleared!")
            else:
                print("No data to clear.")
                
        elif choice == '5':
            # Display current data
            if current_data is None:
                print("No data currently stored.")
            else:
                print(f"\nCurrent data (format: {current_format}):")
                print(current_data)
                
        elif choice == '6':
            # Exit
            print("Thank you for using the Contact Management System!")
            break
            
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()