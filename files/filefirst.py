f = open("file.txt", "w")
for i in range(10):
    f.write(f"{str(i)}\n")
f.close
