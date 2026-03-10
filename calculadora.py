
# Programa Calculadora com IF-Else-ELIF
# 10/03/2026

nu = input("Digite um dos números para escolher a operação: 1-SOMA, 2-SUBTRAÇÃO, 3-MULTIPLICAÇÃO, 4-DIVISÃO, 5-POTENCIAÇÃO, 6-RADICIAÇÃO  ")
nu = int(nu)

if 0 < nu < 7: 
    a = input("Digite o primeiro número: ")
    a = int(a)

    b = input("Digite o segundo número: ")
    b = int(b)

    if nu == 1:
        print(a + b)
        
    elif nu == 2:
        print(a - b)
        
    elif nu == 3: 
        print(a * b)
        
    elif nu == 4:
        print(a / b)
        
    elif nu == 5: 
        print(a ** b)
        
    elif nu == 6:
        print(a ** (1/2))
    
else:
    print("Digite uma opção valida")
   
    
input()
  