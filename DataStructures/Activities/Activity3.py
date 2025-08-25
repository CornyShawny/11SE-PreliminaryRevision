shoppinglist = ["milk", "bread", "eggs"]

while True:
    choice = input("append, remove or view: ")
    if choice.lower() == 'append':
        append = str(input("what do you want to append? "))
        shoppinglist.append(append)
        print(f"{append} has been added.")
    if choice.lower() == 'remove':
        remove = str(input("what do you want to remove? "))
        shoppinglist.remove(remove)
        print(f"{remove} has been removed. ")
    if choice.lower() == 'view':
        print(shoppinglist)