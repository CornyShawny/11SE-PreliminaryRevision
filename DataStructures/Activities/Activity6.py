phone_book = {}

while True:
    choice = input("Would you like to add, view, or delete a contact: ")
    if choice.lower() == 'add':
        name = str(input("Enter a name to add: "))
        phone = int(input("Enter a phone number: "))
        phone_book[name] = phone
        print(phone_book)
    elif choice.lower() == 'view':
        print(phone_book)
    elif choice.lower() == 'delete':
        delete = str(input("What is the name of the contact you want to delete? "))
        del phone_book[delete]
        print(phone_book)