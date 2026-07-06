def split_and_join(line):
    words = line.split(" ")
    result = "-".join(words)
    return result


line = input("enter the string: ")
print(split_and_join(line))