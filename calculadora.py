print("hello world")

historico = []
import math
resultado = 0
import os
def limpar_tela():
     os.system("cls" if os.name == "nt" else "clear")

while True:
     print("---------INÍCIO---------")
     print("O que você desejaria realizar na calculadora?: ")
     print("1- Fazer conta | 2- Ver Histórico | 3-Limpar tela | 4- Sair")

     operacao = input()
     if operacao == "1":
          operacao = input()
          print("Escolha a operação que vai ser realizada: ")
          print("+ = Adicao | - = Subtracao | * = Multiplicacao | / = Divisao | r = Raiz quadrada | ** = Elevar ao quadrado | % = porcentagem ")
          operacao = input()

     elif operacao == "2":
          print("Histórico: ")
          for conta in historico:
               print(conta)

     elif operacao == "3":
          limpar_tela()
          print("Digite 'n' para voltar ao início: ")
          
     elif operacao == "4":
          print("Processo encerrado...")
          break   
     else:
          print("Opção inválida")

     if operacao == "+":
          numero1 = float(input("Digite o primeiro número: "))
          numero2 = float(input("Digite o segundo número: "))
          resultado = numero1 + numero2
          print(numero1, "+", numero2, "=", resultado)
          historico.append(f"{numero1} + {numero2} = {resultado}")

     elif operacao == "-":
          numero1 = float(input("Digite o primeiro número: "))
          numero2 = float(input("Digite o segundo número: "))
          resultado = numero1 - numero2
          print(numero1, "-", numero2, "=", resultado)
          historico.append(f"{numero1} - {numero2} = {resultado}")

     elif operacao == "*":
          numero1 = float(input("Digite o primeiro número: "))
          numero2 = float(input("Digite o segundo número: "))
          resultado = numero1 * numero2
          print(numero1, "*", numero2, "=", resultado)
          historico.append(f"{numero1} * {numero2} = {resultado}")

     elif operacao == "/":
          numero1 = float(input("Digite o primeiro número: "))
          numero2 = float(input("Digite o segundo número: "))
          resultado = numero1 / numero2
          print(numero1, "/", numero2, "=", resultado)
          historico.append(f"{numero1} / {numero2} = {resultado}")

     elif operacao == "r":
          print("Insira o número: ")
          numero1 = float(input())
          resultado = math.sqrt(numero1)
          print("A raiz quadrada é:", resultado)
          historico.append(f"{numero1} = {resultado}")
     
     elif operacao == "**":
          print("Insira o número: ")
          numero1 = float(input())
          resultado = numero1 ** 2
          print("O número elevado ao quadrado é: ", resultado)
          historico.append(f"{numero1}^2 = {resultado}")

     elif operacao == "%":
          print("Insira o número: ")
          numero1 = float(input("Insira a porcentagem (%):"))
          porcentagem = float(input())
          resultado = (numero1 * porcentagem) / 100
          print("O resultado da porcentagem será de: ", resultado)
          historico.append(f"{porcentagem}% de {numero1} = {resultado}")

     continuar = input("Deseja continuar calculando com o resultado? (s/n): ")
     while continuar == "s":
          operacao = input("Digite a operação (+ | - | * | /) ou 'sair': ")
          if operacao == "sair":
               break
          numero1 = float (input("Digite o próximo número:"))
          if operacao == "+":
               resultado = resultado + numero1
               print(numero1, "+", resultado, "=", resultado)
          elif operacao == "-":
               resultado = resultado - numero1
               print(numero1, "-", resultado, "=", resultado)
          elif operacao == "*":
               resultado = resultado * numero1
               print(numero1, "*", resultado, "=", resultado)
          elif operacao == "/":
               resultado = resultado / numero1
               print(numero1, "/", resultado, "=", resultado)

          else:
               print("Operacão inválida!")
               continue

          print("Novo resultado:", resultado)
          historico.append(f"Operação interativa = {resultado}")
          continuar = input("Continuar? (s/n): ")