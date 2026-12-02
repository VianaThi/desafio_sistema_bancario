from time import sleep
saldo = 0
extrato = ""
maximo_saque = 3
limite_saque = 500
quantidade_saque = 0
menu = ("""
[1] Depositar
[2] Sacar
[3] Extrato
[4] Saldo
[5] Sair

""")

while True:
  sleep(.4)
  opcao = int(input(menu))
  

  if opcao == 1:
    sleep(.2)
    deposito = float(input("Digite o valor: "))
    if deposito > 0:
      saldo += deposito
      extrato += f"\nDepositou R$ {deposito:.2f}"
      print("\033[32m\n Depósito realizado!\033[0m")
    else:
      print("\nERRO! Valor inválido. Tente novamente.")

  elif opcao == 2:
    sleep(.4)
    sacar = float(input("\nDigite o valor desejado para saque: "))

    if sacar > saldo:
      print("\033[31m\nSaldo insuficiente!\033[0m")
      
    elif sacar > limite_saque:
      print("\033[33m\nAtenção: valor excede o limite diário.\033[0m")
      sleep(0.2)
      
    elif quantidade_saque >= maximo_saque:
      print("\nExcedeu o limite de saques diário")
      sleep(0.2)
    
    elif sacar <= 0:
      print("\nValor inválido. Tente novamente. ")
      sleep(0.2)
    else:
      saldo -= sacar
      extrato +=  f"\nSacou R$ {sacar:.2f}"
      quantidade_saque += 1
      sleep(.2)
      print("\033[32m\nSaque realizado!\033[0m")

  elif opcao ==3:
    print("\033[34m\nExibindo dados da conta...\033[0m")
    sleep(.2)
    print("="*6, "Extrato", "="*6)
    print(extrato)
    print(f"\033[32m\nSeu saldo é R$ {saldo:.2f}\033[0m")
    print("="*21)
    sleep(1.5)

  elif opcao == 4:
    sleep(.2)
    print(f"\033[32m\nSeu saldo é R$ {saldo:.2f}\033[0m")
    

  elif opcao == 5:
    sleep(.2)
    print("\033[34m\nCancelando acesso.\033[0m")
    sleep(.2)
    break

  else:
    print("\033[31m\nOpção Invalida. Tente novamente.\033[0m")
    sleep(0.2)

