from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    # реалізація класу
		pass

class Phone(Field):
    # реалізація класу
		pass

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # реалізація класу
    
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    # реалізація класу
		pass



# --- Assistant Bot Functions ---
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Контакта немає в книзі."
        except IndexError:
            return "Не вистачає аргументів."
        except TypeError:
            return "Невірна команда або аргументи."
        except Exception as e:
            return f"Неочікувана помилка: {str(e)}"
    return inner

@input_error
def add_contact(args, book):
    name, phone = args
    record = book.find(name)
    if record:
        record.add_phone(phone)
        return "Phone added to existing contact."
    else:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
        return "Contact added."

@input_error
def change_contact(args, book):
    name, phone = args
    record = book.find(name)
    if record and record.phones:
        old_phone = record.phones[0].value
        record.edit_phone(old_phone, phone)
        return "Contact updated."
    else:
        return "Contact not found."

@input_error
def get_phone(args, book):
    name = args[0]
    record = book.find(name)
    if record and record.phones:
        return '; '.join([p.value for p in record.phones])
    else:
        return "Contact not found."

@input_error
def show_all_contacts(book):
    if book.data:
        return '\n'.join([str(record) for record in book.data.values()])
    else:
        return "No contacts found."

def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            if len(args) == 0:
                print("Enter the argument for the command")
            elif len(args) == 1:
                print("Enter the argument for the command")
            elif len(args) == 2:
                print(add_contact(args, book))
            else:
                print("Usage: add username phone")
        elif command == "change":
            if len(args) == 0:
                print("Enter the argument for the command")
            elif len(args) == 1:
                print("Enter the argument for the command")
            elif len(args) == 2:
                print(change_contact(args, book))
            else:
                print("Usage: change username phone")
        elif command == "phone":
            if len(args) == 0:
                print("Enter the argument for the command")
            elif len(args) == 1:
                print(get_phone(args, book))
            else:
                print("Usage: phone username")
        elif command == "all":
            print(show_all_contacts(book))
        elif command == "delete":
            if len(args) == 1:
                if book.delete(args[0]):
                    print("Contact deleted.")
                else:
                    print("Contact not found.")
            else:
                print("Usage: delete username")
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
