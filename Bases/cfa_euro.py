choice = input('choice 1 CFA | choice 2 EURO: ')

if choice == '1' : 
    cfa = float(input('Put your CFA price : '))
    eu = cfa / 655,957 
    print(f'{cfa} cfa equal {eu} euro')
if choice == '2':
    euro = float (input('Put your EURO price: '))
    cfa_conv = euro * 655,957
    print(f"{euro} euro equal {cfa_conv} cfa")
    
