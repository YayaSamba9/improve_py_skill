imc = float(input('Your the IMC : '))

if imc < 18.5:
    print('CATEGORY UNDERWEIGHT ')
elif 18.5<=imc<=25.9:
    print('NORMAL WEIGHT')
elif 25 <= imc <= 29.9:
    print('OVERWEIGHT')
elif 30 <= imc <= 34.9:
    print('ObESITY CLASS1')
elif 35 <= imc <= 39.9 :
    print('OBESITY CLASS2')
elif imc >= 40 :
    print('OBESITY CLASS3')
else:
    print('Not exist')