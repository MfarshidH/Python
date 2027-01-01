
# Contact Management System
# This program allows users to add, view, search, and delete contacts.
# Contact information is stored in a text file.
# Duplicate names are allowed, but duplicate phone numbers are not.

# Define the contacts file name
FILE_NAME = "contacts.txt"


# Validate and normalize a phone number
def validate_phone(number):

    # Remove unnecessary spaces
    number = number.strip()

    # Allow only digits, plus signs, spaces, hyphens, and parentheses
    allowed_characters = "0123456789+ -()"

    # Check for invalid characters
    if not number or any(char not in allowed_characters for char in number):
        return None

    # Check that the plus sign appears only at the beginning
    if number.count("+") > 1 or ("+" in number and not number.startswith("+")):
        return None

    # Extract digits from the phone number
    digits = "".join(char for char in number if char in "0123456789")

    # Check the phone number length
    if not 7 <= len(digits) <= 15:
        return None

    # Return the normalized number
    if number.startswith("+"):
        return "+" + digits

    return digits


# Load contacts from the file
def load_contacts():

    # Create an empty list for contacts
    contacts = []

    # Count lines with an unknown or invalid format
    invalid_lines = 0

    # Open the file for reading
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:

            # Read each line from the file
            for line in f:

                # Remove the newline character
                line = line.rstrip("\r\n")

                # Skip empty lines
                if not line:
                    continue

                # Read contacts saved in the new format
                if "|" in line:
                    name, number = line.split("|", 1)

                # Support contacts saved in the old format
                elif line.startswith('"name": ') and ', "number": ' in line:
                    old_data = line[len('"name": '):]
                    name, number = old_data.split(', "number": ', 1)

                # Mark unknown formats as invalid
                else:
                    invalid_lines += 1
                    continue

                # Check that both fields contain information
                if not name.strip() or not number.strip():
                    invalid_lines += 1
                    continue

                # Add the contact to the list
                contacts.append((name.strip(), number.strip()))

    # Handle a file that does not exist yet
    except FileNotFoundError:
        return [], 0

    # Handle other file access errors
    except OSError as error:
        print(f"File error: {error}")
        return None, 0

    # Return the contacts and invalid line count
    return contacts, invalid_lines


# Save contacts to the file
def save_contacts(contacts):

    # Open the file in write mode
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as f:

            # Write every contact to the file
            for name, number in contacts:
                f.write(f"{name}|{number}\n")

        # Confirm successful saving
        return True

    # Handle file writing errors
    except OSError as error:
        print(f"File error: {error}")
        return False


# Display all contacts
def view_contacts(contacts):

    # Check whether the contact list is empty
    if not contacts:
        print("No contacts found.")
        return

    # Display the contact list
    print("\n--- Contact List ---")

    # Display each contact with its index
    for index, (name, number) in enumerate(contacts, start=1):
        print(f"{index}. Name: {name} | Number: {number}")


# Search for contacts by name
def search_contacts(contacts, search_name):

    # Find all contacts with an exact matching name
    results = [
        contact for contact in contacts
        if contact[0].casefold() == search_name.casefold()
    ]

    # Check whether any contacts were found
    if not results:
        print("Contact not found.")
        return

    # Display all matching contacts
    print("\n--- Search Results ---")

    # Show each matching contact
    for name, number in results:
        print(f"Name: {name} | Number: {number}")


# Start the main program loop
while True:

    # Display the menu and get the user's choice
    input_number = input(
        "\n1. New contact"
        "\n2. View all contacts"
        "\n3. Search contacts"
        "\n4. Delete contact"
        "\nType 'exit' to quit: "
    ).strip()

    # Exit the program
    if input_number.casefold() == "exit":
        print("Goodbye!")
        break

    # Load the latest contact information
    contacts, invalid_lines = load_contacts()

    # Stop the current operation if the file cannot be read
    if contacts is None:
        continue

    # Warn the user about lines with an unknown format
    if invalid_lines:
        print(
            f"Warning: {invalid_lines} invalid line(s) found. "
            "Saving changes is disabled to protect your data."
        )

    # Add a new contact
    if input_number == "1":

        # Get the contact name
        name = input("Enter name: ").strip()

        # Validate the contact name
        if not name or "|" in name:
            print("Invalid name. The name cannot be empty or contain '|'.")
            continue

        # Get the phone number
        raw_number = input("Enter phone number: ").strip()

        # Validate and normalize the phone number
        number = validate_phone(raw_number)

        # Reject invalid phone numbers
        if number is None:
            print("Invalid phone number. Enter 7 to 15 digits.")
            continue

        # Prevent duplicate phone numbers
        if any(validate_phone(existing_number) == number
               for _, existing_number in contacts):
            print("This phone number already exists.")
            continue

        # Protect unknown lines from being overwritten
        if invalid_lines:
            print("Cannot save changes until invalid lines are fixed.")
            continue

        # Add the new contact to the list
        contacts.append((name, number))

        # Save the updated contact list
        if save_contacts(contacts):
            print("Contact added successfully.")

    # View all contacts
    elif input_number == "2":

        # Display the contacts
        view_contacts(contacts)

        # Warn about unreadable lines
        if invalid_lines:
            print(f"{invalid_lines} invalid line(s) were skipped.")

    # Search for a contact
    elif input_number == "3":

        # Get the name to search for
        search_name = input("Enter the name to search: ").strip()

        # Search and display matching contacts
        search_contacts(contacts, search_name)

        # Warn about unreadable lines
        if invalid_lines:
            print(f"{invalid_lines} invalid line(s) were skipped.")

    # Delete a contact
    elif input_number == "4":

        # Check whether the contact list is empty
        if not contacts:
            print("No contacts available to delete.")
            continue

        # Get the name of the contact to delete
        delete_name = input("Enter the name to delete: ").strip()

        # Find all contacts with the requested name
        matching_contacts = [
            (index, contact)
            for index, contact in enumerate(contacts)
            if contact[0].casefold() == delete_name.casefold()
        ]

        # Check whether a matching contact exists
        if not matching_contacts:
            print("Contact not found.")
            continue

        # Display matching contacts for selection
        print("\n--- Matching Contacts ---")

        # Show the original contact indexes
        for index, (name, number) in matching_contacts:
            print(f"{index + 1}. Name: {name} | Number: {number}")

        # Ask which contact should be deleted
        try:
            selected = int(input("Enter the contact number to delete: "))

        # Handle non-numeric selections
        except ValueError:
            print("Invalid selection.")
            continue

        # Check whether the selected number is valid
        matching_indexes = [index + 1 for index, _ in matching_contacts]

        if selected not in matching_indexes:
            print("Invalid contact selection.")
            continue

        # Protect unknown lines from being overwritten
        if invalid_lines:
            print("Cannot save changes until invalid lines are fixed.")
            continue

        # Remove only the selected contact
        contacts.pop(selected - 1)

        # Save the updated contact list
        if save_contacts(contacts):
            print("Contact deleted successfully.")

    # Handle invalid menu choices
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
