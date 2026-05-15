from input_error import input_error

# Parse user input into command and arguments
def parse_input(user_input):
    parts = user_input.split()

    if not parts:
        return "", []
    
    cmd, *args = parts
    cmd = cmd.strip().lower()
    return cmd, *args

# Add a new contact to the dictionary
@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

# Change phone number for an existing contact
@input_error
def change_contact(args, contacts):
    name, phone = args

    if name not in contacts:
        raise KeyError
    
    contacts[name] = phone
    return "Contact updated."

# Show phone number for a specific contact
@input_error
def show_phone(args, contacts):
    name = args[0]
    return contacts[name]

# Show all saved contacts
@input_error
def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

