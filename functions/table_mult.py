def table_de_multi(n,mini, maxi):
    if mini >= maxi :
        print("Le mini est superieur ou egal au maxi ") 
        return
    else:
        for i in range(mini, maxi+1):
            print(f"{n} x {i} = {i*n}")

v = table_de_multi(7,1,13)
# print(v)