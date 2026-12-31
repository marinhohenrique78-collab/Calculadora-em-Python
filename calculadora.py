# Calculadora simples

numero1 = float(input("Escolha um número inteiro"))
numero2 = float(input("Escolha outro número"))

operacao = input("Escolha uma operação: +, -, * ou /")

adicao = (numero1 + numero2)
subtracao = (numero1 - numero2)
multiplicacao = (numero1 * numero2)
divisao = (numero1 / numero2)

if operacao == "+" :
    print(adicao)
elif operacao == "-" :
    print(subtracao)
elif operacao == "*" :
    print(multiplicacao)
elif operacao == "/" :
      if numero1 and numero2 >= 1 :
            print(divisao)
      else :
          print("Não divida por zero")
          print("Operação cancelada")
        
            
        


    
      
