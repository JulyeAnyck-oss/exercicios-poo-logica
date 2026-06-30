altura = float(input("qual a sua altura? "))
peso = float(input("qual o seu peso? "))
imc = peso / (altura * altura)
if imc < 18.5:
    print("você está abaixo do peso")
elif imc >= 18.5 and imc <= 24.9:
    print("você está com o peso normal")
elif imc >= 25 and imc <= 29.9:
    print("você está com sobrepeso")
elif imc >= 30 and imc <= 34.9:
    print("você está com obesidade grau I")
elif imc >= 35 and imc <= 39.9:
    print("você está com obesidade grau II")    
else:
    print("você está com obesidade grau III")     