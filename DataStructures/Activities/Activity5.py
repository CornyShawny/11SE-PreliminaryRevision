stack = []

while True:
    decision = str(input("Do you want to type or undo words from the stack? "))
    if decision == 'type':
        type = str(input("What do you want to type into the stack? "))
        stack.append(type)
    elif decision == 'undo':
        undo = stack.pop()
        print(stack)