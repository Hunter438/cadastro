from time import sleep

# Lista que vai armazenar as pessoas em memória
pessoas = []

# === Função do menu principal ===
def menu():
    print('-=' * 20)
    print('SISTEMA DE CADASTRO DE PESSOAS'.center(40))
    print('-=' * 20)
    print('1 - Cadastrar pessoa')
    print('2 - Listar pessoas')
    print('3 - Remover pessoa')
    print('0 - Sair')
    print('-=' * 20)

# === Função para cadastrar ===
def cadastrarPessoa(pessoas):
    nome = input('Nome: ').strip()
    idade = input('Idade: ').strip()
    if nome == '' or idade == '':
        print('⚠️ Dados inválidos. Tente novamente.')
        return
    pessoa = {'nome': nome, 'idade': idade}
    pessoas.append(pessoa)
    with open('cadastro.txt', 'a') as arquivo:
        arquivo.write(f"{nome};{idade}\n")
    print(f'✅ {nome} foi cadastrado(a) com sucesso!')

# === Função para listar ===
def listarPessoas(pessoas):
    if len(pessoas) == 0:
        print('📭 Nenhuma pessoa cadastrada.')
        return
    print('\nLISTA DE PESSOAS:')
    print('-' * 40)
    for i, p in enumerate(pessoas, start=1):
        print(f"{i}. {p['nome']} ({p['idade']} anos)")
    print('-' * 40)

# === Função para remover ===
def removerPessoa(pessoas):
    if not pessoas:
        print('📭 Nenhuma pessoa para remover.')
        return
    listarPessoas(pessoas)
    try:
        pos = int(input('Digite o número da pessoa que deseja remover: ')) - 1
        if 0 <= pos < len(pessoas):
            pessoa_removida = pessoas.pop(pos)
            print(f"❌ {pessoa_removida['nome']} foi removido(a) com sucesso!")

            # Atualiza o arquivo com a lista nova
            with open('cadastro.txt', 'w') as arquivo:
                for p in pessoas:
                    arquivo.write(f"{p['nome']};{p['idade']}\n")

        else:
            print('⚠️ Número inválido.')
    except ValueError:
        print('⚠️ Entrada inválida, digite apenas números.')

# === Programa principal ===
while True:
    menu()
    try:
        opc = int(input('Escolha uma opção: '))
    except (ValueError, TypeError):
        print('⚠️ ERRO: digite um número válido.')
        continue

    if opc == 1:
        cadastrarPessoa(pessoas)
        sleep(1)
    elif opc == 2:
        listarPessoas(pessoas)
        sleep(1)
    elif opc == 3:
        removerPessoa(pessoas)
        sleep(1)
    elif opc == 0:
        print('👋 Saindo... Volte sempre!')
        break
    else:
        print('⚠️ Opção inválida! Tente de novo.')
        continue
