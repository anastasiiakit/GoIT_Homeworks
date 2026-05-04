def parse_input(user_text):
    command, *words = user_text.split()
    command = command.strip().lower()
    return command, *words


def add_contact(words, contacts):
    name, phone = words
    contacts[name] = phone
    return "Contact added."


def change_contact(words, contacts):
    name, phone = words

    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."


def show_phone(words, contacts):
    name = words[0]

    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."


def show_all(contacts):
    if not contacts:
        return "No contacts found."

    text = ""

    for name, phone in contacts.items():
        text += f"{name}: {phone}\n"

    return text


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_text = input("Enter a command: ")
        command, *words = parse_input(user_text)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(words, contacts))

        elif command == "change":
            print(change_contact(words, contacts))

        elif command == "phone":
            print(show_phone(words, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()