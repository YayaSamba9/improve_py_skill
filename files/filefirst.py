import os
# To write in file 
# f = open("file.txt", "w")
# for i in range(10):
#     f.write(f"{str(i)}\n")
# f.close

if os.path.exists("file"):
    os.rmdir("file")
# To get a good path
# filename = os.path.join("file","file.txt")

filename = "file.txt"
# If the file exist 
if not os.path.exists(filename):
    print("ERROR: file not exist")
else:
    # To read
    fi= open(filename,"r")
    txt = fi.read()
    print(txt)
    fi.close