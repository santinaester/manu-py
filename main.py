# print("ola mundo!")

# nome = "joão

# senha = input("Digite uma senha: ")

# if senha == "abóbora":
#     print("senha correta!")

# # elif senha == "chevette:"
#     print ("senha correta")

# else:
#     print("senha errada")
    #  case _:
        #   print("nao existe essa opicao, digite de 1 a 10 ")

print("bem-vindo ao bot da manu ;p")
opcao = input("digite um valor de 01 a 10: ")

match opcao: 
    case "1" : 
         print("Falar com um robo... ")
         print("voce deseja continuar falando om um robo? ")
         robo = input (" digite a sua troca ")
         if robo == "ia":
              print("voce continuira o atendimento com o robo")
         elif robo == "pre atendimento":
              print("agurde um momento...")
         else:
              print("voce ira redirecionado para um atendente...")



    case "2" : 
          print("Falar com atendente... ")
          print("voce esta sendo redirecionado para um atendente... ")
          atendente = input (" digite o atendimento desejado: ")
          if  atendente == "SAC":
             print("voce sera deslocado para o SAC")
          elif atendente == "RH":
             print ("voce sera deslocado para o RH")
          else:
             print("ser realocado para outro setor...")

                        

    case "3" : 
         print("atendimentos gerais... ")
         print("esta procurando um atendente... ")
         atendente = input (" o que voce de deseja? ")
         if  atendente == "PEDIR BOLETO":
          print("voce está sendo realocado para um atendimeno")
         elif atendente == "PAGAR":
          print ("voce ja ira ser realocado para um atendimento")
         else:
          print("receber ou pagar direto...")



    case "4" : 
         print("Segunda via da fatura ")
         print("procurando as suas faturas... ")
         fatura = input (" data de validade da sua fatura ")
         if  fatura == "PAGAR TODAS AS FATURAS":
              print("voce deseja pagar todas as suas faturas?")
         elif fatura == "PAGAR  SO A DO MES":
              print ("voce deseja pagar so uma fatura?")
         else:
              print("modos de pagamentos...")


    case "6" : 
         print("Pagar boleto ")
         print("SEMPRE PAGAR NO FINAL OU COMECO DO MES ")
         boleto = input (" escolha a data desejada ")
         if  boleto == "PAGAR TODO COMECO DO MES ":
              print("sempre pagar dia 05 ")
         elif boleto == "PAGAR  TODO FINAL DE MES ":
              print ("pagar nos dias 30 ")
         else:
              print("pagar no dia 20")



    case "7" : 
         print("pagar no pix ")
         print("SEMPRE ESCOLHER O MODO DO PIX ")
         pix = input (" escolha modo de pagamento ")
         if  pix == "PAGAR NO PIX TRADICONAL ":
              print("pagar quando eu quiser ")
         elif pix == "PAGAR NO PIX AGENDADO ":
              print ("escolher uma data para pagar agendado")
         else:
              print("efetuar pagamento")





    case "8" : 
         print("pagar no debito ou credito")
         print("PAGAR NO CARTAO")
         metodo = input (" escolha O MODO ")
         if  metodo == "PAGAR NO DEBITO ":
              print("sempre pagar a vista")
         elif metodo == "PAGAR EM ATE 2 VEZES ":
              print ("parcelar em ate 2 vezes sem juros ")
         else:
              print("parcelar acima de 3 parcela")





    case "9": 
         print("Pagamento finalizado")
         print("PAGAMENTO EFETUADO COM SUCESSO ")
         pagamento = input (" escolha o local do recebimento ")
         if  pagamento == "RECEBER SEMPRE NO EMAL ":
              print("receber no emal")
         elif pagamento == "RECEBER NO WHATSAPP ":
              print ("receber no whatsapp")
         else:
              print("outro metodo...")





    case "10": 
         print("receber extrato")
         print("ONDE DESEJA RECEBER O EXTRATO?")
         extrato = input (" escolha onde receber")
         if  extrato == "RECEBER NO EMAL ":
              print("sempre receber no emal")
         elif extrato == "RECEBER NO WHATSAPP ":
              print ("sempre receber no whatsapp")
         else:
              print("sempre escolher onde receber")


    case _:
          print("nao existe essa opicao, digite de 1 a 10 ")


