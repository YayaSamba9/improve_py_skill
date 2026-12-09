def element_liste(e, li):
    for lis in li:
        if e.lower() == lis.lower() : 
            return True
        return False

liste = ["Yahya","Ibrahim", "Aboulma-Ali", "Moussa"]

if element_liste ("yahya", liste):
    print("Il est la")
else:
    print("Il est pas la ")