#informações da locadora
filmes = [ "Guardiões da galáxia" , "A cinco passos de você" , "Harry Potter" , "Creed" , "As branquelas"] #lista de filmes disponiveis para aluguel e c


filmesAlugados = [] #lista de filmes alguados para controle

client = []  #lista de clientes para controle de aluguel e devolução de filmes

def alugarFilme(nome, filme): #função para alugar um filme, recebe o nome do cliente e o filme que deseja alugar
    nome = input("Digite seu nome: ") #solicita o nome do cliente para controle de aluguel
    nome = nome.capitalize() #formata o nome do cliente para evitar erros de digitação e facilitar a busca na lista de clientes
    client.append(nome) #adiciona o nome do cliente na lista de clientes para controle de aluguel e devolução de filmes
    print("Filmes disponíveis para aluguel: ") #exibe a lista de filmes disponíveis para aluguel
    for i in filmes: #exibe cada filme disponível para aluguel
        print(i) #exibe o nome do filme disponível para aluguel
        
    filme = input("Digite o nome do filme que deseja alugar: ") #solicita o nome do filme que o cliente deseja alugar
    filme = filme.title() #formata o nome do filme para evitar erros de digitação e facilitar a busca na lista de filmes disponíveis para aluguel
    if filme in filmes:#verifica se o filme solicitado pelo cliente está disponível para aluguel
        print("Filme alugado com sucesso!")#exibe uma mensagem de sucesso para o cliente
        filmes.remove(filme) #remove o filme alugado da lista de filmes disponíveis para aluguel
        filmesAlugados.append(filme) #adiciona o filme alugado na lista de filmes alugados para controle de aluguel e devolução de filmes
    else:#se o filme solicitado pelo cliente não estiver disponível para aluguel, exibe uma mensagem de erro para o cliente
        print("Filme não disponível para aluguel.") #exibe uma mensagem de erro para o cliente caso o filme solicitado não esteja disponível para aluguel
    
def devolverFilme(nome, filme): #função para devolver um filme, recebe o nome do cliente e o filme que deseja devolver
    nome = input("Digite seu nome: ") #solicita o nome do cliente para controle de devolução
    nome = nome.capitalize() #formata o nome do cliente para evitar erros de digitação e facilitar a busca na lista de clientes
    
    if nome in client: #verifica se o nome do cliente está na lista de clientes para controle de devolução
        filme = input("Digite o nome do filme que deseja devolver: ") #solicita o nome do filme que o cliente deseja devolver
        filme = filme.title() #formata o nome do filme para evitar erros de digitação e facilitar a busca na lista de filmes alugados para controle de devolução 
        
        if filme in filmesAlugados: #verifica se o filme solicitado pelo cliente para devolução está na lista de filmes alugados para controle de devolução
            print("Filme devolvido com sucesso!") #exibe uma mensagem de sucesso para o cliente caso o filme solicitado para devolução esteja na lista de filmes alugados para controle de devolução
            filmesAlugados.remove(filme) #remove o filme devolvido da lista de filmes alugados para controle de devolução
            filmes.append(filme) #adiciona o filme devolvido na lista de filmes disponíveis para aluguel
        else:#se o filme solicitado pelo cliente para devolução não estiver na lista de filmes alugados para controle de devolução, exibe uma mensagem de erro para o cliente
            print("Você não alugou esse filme.") #exibe uma mensagem de erro para o cliente caso o filme solicitado para devolução não esteja na lista de filmes alugados para controle de devolução
            
    else: #se o nome do cliente não estiver na lista de clientes para controle de devolução, exibe uma mensagem de erro para o cliente
        print("Nome não encontrado. Por favor, alugue um filme primeiro.") #exibe uma mensagem de erro para o cliente caso o nome do cliente não esteja na lista de clientes para controle de devolução, indicando que o cliente deve alugar um filme primeiro para poder devolver um filme

while True:
    print("Bem-vindo à locadora! O que você deseja fazer?") #exibe um menu para o cliente escolher entre alugar um filme, devolver um filme ou sair da locadora
    print("1 - Alugar um filme") #exibe a opção de alugar um filme para o cliente
    print("2 - Devolver um filme") #exibe a opção de devolver um filme para o cliente
    print("3 - Sair") #exibe a opção de sair da locadora para o cliente
    
    escolha = input("Digite o número da opção desejada: ") #solicita ao cliente que digite o número da opção desejada para alugar um filme, devolver um filme ou sair da locadora
    
    match escolha: #utiliza a estrutura de controle de fluxo match-case para verificar a escolha do cliente e executar a função correspondente para alugar um filme, devolver um filme ou sair da locadora
        case "1": #se a escolha do cliente for "1", chama a função alugarFilme para alugar um filme para o cliente
            alugarFilme(client, filmes) #chama a função alugarFilme para alugar um filme para o cliente, passando a lista de clientes e a lista de filmes disponíveis para aluguel como argumentos
        case "2": #se a escolha do cliente for "2", chama a função devolverFilme para devolver um filme para o cliente
            devolverFilme(client, filmesAlugados) #chama a função devolverFilme para devolver um filme para o cliente, passando a lista de clientes e a lista de filmes alugados para controle de devolução como argumentos
        case "3": #se a escolha do cliente for "3", exibe uma mensagem de agradecimento e encerra o programa
            print("Obrigado por usar a locadora! Até a próxima!") #exibe uma mensagem de agradecimento para o cliente e encerra o programa
            break     #encerra o loop while para sair da locadora
        case _:       #se a escolha do cliente não for "1", "2" ou "3", exibe uma mensagem de erro para o cliente indicando que a opção escolhida é inválida
            print("Opção inválida. Por favor, tente novamente.")     #exibe uma mensagem de erro para o cliente caso a opção escolhida seja inválida, indicando que o cliente deve tentar novamente para escolher uma opção válida