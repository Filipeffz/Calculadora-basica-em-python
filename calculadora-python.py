numero1 = 0
numero2 = 0
resultado = 0
operacao = 0

while True:
    print("\n=====CALCULADORA=====",
          "\n Digite 1 para somar +",
          "\n Digite 2 para subtrair - ",
          "\n Digite 3 para multiplicar * ",
          "\n Digite 4 para dividir / ",
          "\n Digite 0 para sair")
    
    operacao = int(input("Escolha uma opção: "))
   
    if operacao == 0:
        print("Saindo...")
        break
    elif operacao not in (1, 2, 3, 4): 
        print("Operação inválida!")
        continue
    
    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))

    if operacao == 1: 
        resultado = numero1 + numero2
        print("O resultado da operação vai ser:", resultado)
    elif operacao == 2:
        resultado = numero1 - numero2
        print("O resultado da operação vai ser:", resultado)
    elif operacao == 3:
        resultado = numero1 * numero2
        print("O resultado da operação vai ser:", resultado)
    elif operacao == 4:
        if numero2 == 0:
            print("Erro: não é possível dividir por zero!")
        else:
            resultado = numero1 / numero2
            print("O resultado da operação vai ser:", resultado)
