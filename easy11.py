"""Consider a list (list = []). 
You can perform the following commands:

insert i e: Insert integer  at position i.
print: Print the list.
remove e: Delete the first occurrence of integer e.
append e: Insert integer e at the end of the list.
sort: Sort the list.
pop: Pop the last element from the list.
reverse: Reverse the list.
Initialize your list and read in the value of n followed
by n lines of commands where each command will be of the 7 types listed above. 
Iterate through each command in order and perform the corresponding operation on your list."""

if __name__ == '__main__':
    lst = []
    N = int(input())

    for _ in range(N):
        command_line = input().split()
        command = command_line[0]
        args = command_line[1:]

        if command == "insert":
            lst.insert(int(args[0]), int(args[1]))
        elif command == "print":
            print(lst)
        elif command == "remove":
            lst.remove(int(args[0]))
        elif command == "append":
            lst.append(int(args[0]))
        elif command == "sort":
            lst.sort()
        elif command == "pop":
            lst.pop()
        elif command == "reverse":
            lst.reverse()
