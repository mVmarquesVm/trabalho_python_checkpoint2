# trabalho_python_checkpoint2
O trabalho foi escolhido para ser feito foi um validador de cadastros de clientes


Validador de Cadastros de Clientes
Este projeto consiste em um sistema de tratamento de dados desenvolvido em Python. O objetivo principal é receber uma lista de informações brutas de clientes e realizar uma filtragem para garantir que apenas cadastros padronizados e corretos entrem no banco de dados.
O que o sistema faz
O script processa quatro informações principais e aplica regras específicas para cada uma:
Nomes: Remove espaços em branco desnecessários no início ou fim e padroniza as iniciais para maiúsculas.
Documentos (CPF e Telefone): Limpa qualquer símbolo, ponto ou traço, validando o registro apenas pela quantidade de dígitos numéricos.
E-mails: Verifica a estrutura básica, garantindo a presença do "@" e do domínio correto.
Idade: Converte o dado para número inteiro e valida se o usuário tem entre 18 e 110 anos.

Outras funções:
Tratamento de Erros: O código utiliza blocos try/except na conversão da idade. Isso impede que o sistema pare de funcionar caso alguém digite um texto (como "vinte anos") onde deveria haver um número.
Relatório de Falhas: Quando um cadastro é considerado inválido, o sistema não apenas o descarta, mas cria uma lista de "motivos" detalhando exatamente o que precisa ser corrigido naquele registro.
Segurança em Testes: O uso da estrutura if __name__ == "__main__": permite que o script seja testado isoladamente sem interferir em outras partes de um sistema maior caso seja importado no futuro. (Esse em específico eu estou testando ainda, mas a princípio seria isso)
Como funciona a execução
Ao rodar o arquivo, o sistema utiliza uma lista de teste contendo diversos cenários (dados perfeitos, dados com erros de digitação e dados fora das regras). O resultado é exibido no console separando os clientes aptos dos que possuem pendências.

Autor: Matheus Marques De Souza
Turma: primeira turma de Eng. de Software na modalidade semipresencial da faculdade FIAP Porto Alegre.