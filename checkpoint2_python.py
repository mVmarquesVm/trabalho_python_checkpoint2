# O desafio selecionado foi identificar usuários que inseriram suas informações para que o banco de dados valide se o cadastro 
# está correto de acordo com as regras de validação

#aqui temos funções, elas servirão para não fazer inúmeros códigos e sim apenas chamar as funções

#função de tratamento de números
def tratamento(x:str) -> str:
    if not x: #se estiver vázio já é descartado o número
        return ''
    return ''.join([numero for numero in str(x) if numero.isdigit()]) #produz uma lista para aprovar apenas digitos, depois unifica
    #todos os indícies da lista, formando um único dado que será usado na verificação mais para frente

#função para validar se o cpf está no formato correto
def validar_cpf(cpf: str) -> bool:
    tratamento_p_cpf = tratamento(cpf)
    #todo CPF tem apenas 11 números, logo isso será uma condição de verificação
    return len(tratamento_p_cpf) == 11

#função para validar se o telefone está no formato correto
def validar_telefone(telefone: str) -> str:
    numero_tratado = tratamento(telefone)
    #caso seja um número residencial será 8 digitos + 2 do DDD e + 2 do DDI, se for smartphone será 9 + os respectivos números
    return len(numero_tratado) in (13, 12)
    
#função para validar se o email está no formato correto
def validar_email(email: str) -> bool:
    if not email:
        return False
    #trata o email
    email = str(email).strip().lower()
    #"lista temporária" dentro da função para verificar se o domínio é válido
    return '@' in email and '.com' in email.split('@')[-1]

#função para validar se o nome está no formato correto
def limpar_nome(nome: str) -> str:
    if not nome: #se estiver vázio já é descartado o nome
        return ''
    #verificar se há apenas letras
    if not any(letra.isalpha() for letra in nome):
        return ''
    #retira os espaços do início e do final do nome e retorna o dado com as inicias do nome em maiúsculo
    return nome.title().strip()
#OBS: tudo que é descartado mais para frente vai para a lista de motivos


############################################################################################################################################
#=================== parte principal do código, onde vai checar os dados dos clientes e conferir o formato ===============================#

def processar_clientes(lista_clientes: list) -> tuple: #o símbolo -> indica que ele deve retornar o dado seguido da seta, no caso uma tupla
    #abaixo listas que serão utilizadas para identificar se o cliente é válido ou não
    validos = []
    invalidos = []
    for cliente in lista_clientes: #para cada indície no parâmetro
        motivos = []
        cliente_limpo = {}
        
        #NOME
        nome_limpo = limpar_nome(cliente.get('nome','')) #puxa a chave do cliente já faz a limpeza, 
        #adicionando letras maiúsculas no início de cada nome e sobrenome
        if len(nome_limpo) <3: #verifica se tem a quantidade minima de caractteres
            motivos.append('Nome muito curto, vázio ou inválido') #caso não seja um nome válido entra na lista de motivos
        else:
            cliente_limpo['nome'] = nome_limpo #caso o dado esteja válido,
        #ele adiciona à chave correspondente ao dado e adiciona no dicionário
        
        #IDADE
        try: #tratamento de exceções, neste caso, 
        #esse bloco foi feito para tratar dados que podem não entrar como strings, evitando que o código quebre
            idade = int(cliente.get('idade', 0))
            if 18 <= idade <= 110: #verifica se a idade do cliente está dentro do que é válido
                cliente_limpo['idade'] = idade #caso o dado seja válido,
        #ele adiciona à chave correspondente ao dado e adiciona no dicionário
            else:
                motivos.append('Idade fora da faixa permitida') #caso seja uma idade fora da faixa etária permitida
        except(ValueError, TypeError): #caso dê esses erros, ele imprime essa mensagem de erro:
            motivos.append('O dado informado não é um número') #mensagem de erro para a lista de motivos

        #EMAIL
        if validar_email(cliente.get('email','')): #pega a chave e começa o processo de validação
            cliente_limpo['email'] = str(cliente.get('email', '')).strip().lower() #caso o dado seja válido,
        #ele adiciona à chave correspondente ao dado e adiciona no dicionário
        else:
            motivos.append('Email inválido') #avisa que o dado está inválido
        
        #NÚMERO DE TELEFONE:
        if validar_telefone(cliente.get('telefone','')): #pega a chave e começa o processo de validação
            cliente_limpo['telefone'] = tratamento(cliente.get('telefone', ''))#caso o dado seja válido,
        #ele adiciona à chave correspondente ao dado e adiciona no dicionário
        else:
            motivos.append('Telefone inválido') #avisa que o dado está inválido
        
        #CPF:
        if validar_cpf(cliente.get('cpf','')): #pega a chave e começa o processo de validação
            cliente_limpo['cpf'] = str(cliente.get('cpf', '')) #caso o dado seja válido,
        #ele adiciona à chave correspondente ao dado e adiciona no dicionário
        else:
            motivos.append('CPF inválido') #avisa que o dado está inválido
        
        if not motivos: #caso não tenha mais motivos:
            validos.append(cliente_limpo)
        else:
            dados_inv = cliente.copy()
            dados_inv['motivos'] = motivos
            invalidos.append(dados_inv) #faz a cópia dos clientes e coloca os que foram inválidos no dicionário de inválidos
    return validos, invalidos #listas prontas

if __name__ == '__main__': #isso aqui é bom para testes mais seguros

    #abaixo temos a lista para teste:
    clientes_teste = [
        # 4 Clientes Válidos
        {
            "nome": "   João Silva  ",
            "idade": "25",
            "email": "joao.silva@gmail.com",
            "telefone": "+55(51)99999-8888",
            "cpf": "123.456.789-00"
        },
        {
            "nome": "  ana beatriz souza  ",
            "idade": 22,
            "email": "ana.souza@outlook.com",
            "telefone": "5511988887777",
            "cpf": "22233344455"
        },
        {
            "nome": "CARLOS EDUARDO",
            "idade": "45",
            "email": "cadu@empresa.com",
            "telefone": "+55 (11) 91234-5678",
            "cpf": "333.444.555-66"
        },
        {
            "nome": "Fernanda Lima",
            "idade": 110,
            "email": "fer_lima@provedor.com",
            "telefone": "011977776666",
            "cpf": "444.555.666-77"
        },
        
        # 4 Clientes Inválidos
        {
            "nome": "Lu",  # Nome muito curto (menos de 3 letras)
            "idade": "17", # Idade abaixo da faixa (18-110)
            "email": "lu@gmail.com",
            "telefone": "999999999", # Telefone curto demais
            "cpf": "000.111.222-3"    # CPF faltando dígitos
        },
        {
            "nome": "Roberto Carlos",
            "idade": 150, # Idade acima da faixa (110)
            "email": "roberto@uol", # E-mail sem o ".com"
            "telefone": "não tem",  # Texto onde deveria ser número
            "cpf": "999888777"      # CPF faltando dígitos
        },
        {
            "nome": "Maria Oliveira",
            "idade": 30,
            "email": "maria_oliveira@", # E-mail sem o domínio e o .com
            "telefone": "51987654321",
            "cpf": "98765432100"
        },
        {
            "nome": "   Pedro   ",
            "idade": "abc", # Texto onde deveria ser número
            "email": "pedro@hotmail.com.br",
            "telefone": "", # Telefone vázio
            "cpf": "111.222.333-44"
        },

    ]
    
    validos, invalidos = processar_clientes(clientes_teste) #usamos as listas que criamos para produzir o que foi aprovado e desaprovado
    
    #mede a quantidade de válidos e inválidos
    print(f"Clientes válidos: {len(validos)}")
    print(f"Clientes inválidos: {len(invalidos)}")
    print("\nInválidos:")

    #para cada inválido, mostre em tela
    for inv in invalidos:
        print(inv)