with open("sample.txt","w") as file:
    file.write("Hi I am penguin I am 1 year old")
file.close()

with open("sample.txt","r") as file:
    data = file.readlines()
    print("words in this file are.....")
    for line in data:
        word = line.split()
        print(word)
file.close()
