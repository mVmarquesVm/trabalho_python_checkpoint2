# O desafio selecionado foi identificar usuários que inseriram suas informações corretamente para que o banco de dados valide se o cadastro 
# está correto de acordo com as informações do usuário
#caracteres que não podem ir para o banco de dados com CPF ou Telefone
t_numero = '!.,()-_*/&¨¬%¢$£#³@²¹?°ªº`][}{><₢ +=:;'
#aqui temos funções, elas serviram para não fazer inúmeros códigos e sim apenas chamar as funções
def tratamento(x):
    for i in t_numero:
        x = x.replace(i, '') #retira tudo que não for número
    return x #retorna com a lista corrigida

#função para validar se o cpf está no formato correto
def validar_cpf(cpf: str) -> str:
    tratamento_p_cpf = tratamento(cpf)
    
    if len(tratamento_p_cpf) == 11:
        return tratamento_p_cpf
    else:
        return 'Seu dado está incorreto, tente novamente'

#função para validar se o telefone está no formato correto
def validar_telefone(telefone: str) -> str:
    numero_tratado = tratamento(telefone)

    if len(numero_tratado) == 13:
        return numero_tratado
    else:
        return 'Seu número está incorreto, tente novamente'
    
#função para validar se o email está no formato correto
def validar_email(email: str) -> bool:
    if not email:
        return False
    email = str(email).strip().lower()
    return '@' in email and '.com' in email.split('@')[-1]

############################################################################################################################################