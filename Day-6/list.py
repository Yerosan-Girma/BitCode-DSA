# Create an empty list
my_list = []

# Number of commands
n = int(input("enter the number of commands: "))

# Process each command
for _ in range(n):

    parts = input().split()       
    command = parts[0]            

    if command == "insert":
        index = int(parts[1])
        value = int(parts[2])
        my_list.insert(index, value)

    elif command == "append":
        value = int(parts[1])
        my_list.append(value)

    elif command == "remove":
        value = int(parts[1])
        my_list.remove(value)

    elif command == "sort":
        my_list.sort()

    elif command == "pop":
        my_list.pop()

    elif command == "reverse":
        my_list.reverse()

    elif command == "print":
        print(my_list)
        