# .csv (comma separated value)
#  .text (text file)

# with open("message.txt","w") as file:
#     file.write("I lover you")

# with open("message.txt","a") as file:
#     file.write("I lover you")


with open("message.txt","r") as file:
    text = file.read()
    print(text)