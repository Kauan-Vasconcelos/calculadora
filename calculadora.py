

def soma (number1, number2):
    return number1 + number2
    

def sub(number1, number2):
    return number1 - number2
    

def div(number1, number2):
    if number2 == 0:
        return "Erro: divisão por 0"
    return number1 / number2
     

def mult(number1, number2):
    return number1 * number2

operacoes = {   #dicionario
    1: soma,
    2: sub,
    3:div,
    4:mult
}

    
while True:
    print("-"*20)
    
    while True: 
        try: 
            number1 = float(input("Digite o primeiro numero: "))  #Nesse bloco, caso você coloque algo que nao seja um numero, ele faz nao dar erro e volta o loop
            break
        except ValueError:                                        # Usando o try e except ValueError:
            print('Isso não é um numero, tente novamente!')
            continue


    print("-"*20)
    while True:

        try:
            number2 = float(input("Digite o segundo numero: ")) #mesma coisa do bloco de cima
            break        
        except ValueError:
            print('Isso não é um numero, tente novamente!')


    print("-"*20)

    print("1 - soma")
    print("2 - subtração")
    print("3 - divisão")
    print("4 - multiplicação")

    print("-"*20)

    operacao = int(input('Escolha uma das opções acima:  '))

    print("-"*20)


    if operacao in operacoes: #verificar se há dentro do dic
        funcao = operacoes[operacao] #pegar o numero q foi passado e conciliar com o dic
        #isso foi usado justamente para substituir varios if e elif que existia no codigo
        resultado = funcao(number1, number2) #executa a operação chamada
        print(f'o resultado é: {resultado}')
    elif operacao not in operacoes : #verificar o que foi passado, se não existe dentro do dic
        print("Número não encontrado! Tente novamente.")
        continue  # volta ao início do while
    



    resp = input("deseja continuar com a operação ? s/n: ").lower() #lower serve para deixar tudo que o "cliente" escreve minusculo, minimizando a margem de erro

    if resp == 'n':
        break






    



