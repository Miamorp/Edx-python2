#Ask user for their name  no space all entry must be capitalized
# name=input("What is your name buddy?").strip().title()

# # Split user's ame ito first name and last name
# first,last=name.split(" ")

# # print(f"Hello {name}")
# print(f"Hello {last}")


def main():
    x=int(input("Enter a number."))
    print("number is",square(x))

def square(n):
    return n*n 
main()