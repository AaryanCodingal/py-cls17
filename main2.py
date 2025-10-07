new_file = open("new_file.txt", "x")
new_file.close()


import os
print("checking if my_file exists or not...")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
    print("the file is removed")
else:
    print("the file does not exist")

my_file = open("my_file.txt", "w")
my_file.write(" Birds Birds Birds Birds Birds Birds Birds ")
my_file.close()

os.rmdir('test')