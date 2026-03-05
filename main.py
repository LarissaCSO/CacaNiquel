import random
import time

print("¬ CAÇA NIQUEL ¬")

carregando = input("Pressione enter para carregar o jogo.")

carregando_animacao = ["Carregando.", "Carregando..", "Carregando..."]

for i in range(3):
    print(carregando_animacao[i % len(carregando_animacao)], end='\r')
    time.sleep(1.0)

print("Bem-vindo(a)!")
print("Parabéns! Seu saldo inicial é de R$100,00. Boa sorte!")

saldo = 100  

while True:
    print(f"Saldo: R${saldo:.2f}")
    aposta = input("Digite o valor da aposta ou sair para encerrar: ")

    if aposta.lower() == 'sair':
        print("Encerrando o jogo. Obrigado por jogar!")
        break

    if not aposta.replace('.', '', 1).isdigit():
        print("Valor inválido. Por favor, digite um número válido.")
        continue

    aposta = float(aposta)

    if aposta <= 0:
        print("Valor da aposta deve ser maior que zero.")
        continue

    if aposta > saldo:
        print("Saldo insuficiente!")
        continue

    saldo -= aposta  

    girando_animacao = ["Girando.", "Girando..", "Girando..."]

    for i in range(3):
        print(girando_animacao[i % len(girando_animacao)], end='\r')
        time.sleep(1.0)

    simbolos = ['🎯', '🏆', '💎', '🍀', '🔔', '📿']
    resultado = [random.choice(simbolos) for _ in range(3)]

    print("Resultado:", ' '.join(resultado))

    if resultado[0] == resultado[1] == resultado[2]:
        premio = aposta * 10
        saldo += premio
        print(f"Parabéns! Você ganhou R${premio:.2f}!")
    else:
        print("Que pena! Você perdeu a aposta.")

    if saldo <= 0:
        print("Você ficou sem saldo, fim de jogo.")
        continuar = input("Deseja continuar jogando? 'S' para 'SIM' ou 'N' para 'NÃO': ")

        if continuar.lower() == 'n':
            print("Encerrando o jogo. Obrigado por jogar!")
            break

        elif continuar.lower() == 's':
            opcao = input("Depositar ou pedir crédito? 'D' para DEPOSITAR ou 'C' para CRÉDITO: ")
            
            if opcao.lower() == 'd':
                deposito = float(input("Digite o valor do depósito (mínimo R$10,00):"))

                if deposito >= 10:
                    saldo += deposito
                    print(f"Depósito de R${deposito:.2f} realizado com sucesso!")

                else:
                    print("Valor mínimo para depósito é R$10,00.")
                    looping = False
    
                    while not looping:
                        deposito = float(input("Digite o valor do depósito: "))
                        
                        if deposito >= 10:
                            looping = True
                            saldo += deposito
                            print(f"Depósito de R${deposito:.2f} realizado com sucesso!")
                            
                        else:
                         print("Valor mínimo para depósito é R$10,00.")
                        
            elif opcao.lower() == 'c':
                credito = float(input("Digite o valor do crédito (mínimo R$30,00): "))

                if credito >= 30:
                    saldo += credito
                    print(f"Crédito de R${credito:.2f} concedido!")
                    

                else:
                    print("Valor mínimo para crédito é R$30,00.")
                    looping = False
                    
                    while not looping:
                        credito = float(input("Digite o valor do crédito (mínimo R$30,00): "))
                        
                        if credito >= 30:
                            looping = True
                            saldo += credito
                            print(f"Crédito de R${credito:.2f} concedido! Novo saldo: R${saldo:.2f}")

                        else:
                            print("Valor mínimo para crédito é R$30,00.")


                        
            else:
             print("Opção inválida. Digite apenas 'D' ou 'C'.")
             continue
