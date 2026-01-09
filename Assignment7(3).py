#Assignment 7
#Q3: Display ASCII code of each character

text = input("Enter a string: ")
for char in text:
    print(f"{char} : {ord(char)}")
