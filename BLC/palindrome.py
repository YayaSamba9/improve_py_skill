mot = input("Entrez un mot: ")
rev = ""
for i in mot:
    rev = i + rev
    # print(rev)
if rev == mot:
    print(rev)
    print("Palindrome")
else:
    print("Non Palindrome")
    





