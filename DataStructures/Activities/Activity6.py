phone_book = {}

while True:
    choice = input("Would you like to add, look up, or delete a contact: ")
    if choice.lower() == 'add':
        name = str(input("Enter a name to add: "))
        phone = int(input("Enter a phone number: "))
        phone_book[name] = phone
        print(phone_book)
    elif choice.lower() == 'view':
        