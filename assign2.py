# Check if a number is even or odd

# get the number from the user
num = int(input("Enter a number: "))

# decide using the remainder when divided by 2
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
   