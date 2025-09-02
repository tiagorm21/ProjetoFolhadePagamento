#Funções
def calcular_inss(salario_bruto):
    #Valor do desconto do INSS com base no salário bruto.
    if salario_bruto <= 1412.00:
        return salario_bruto * 0.075
    elif salario_bruto <= 2666.68:
        # 7.5% sobre a primeira faixa + 9% sobre o que excede
        return (1412.00 * 0.075) + ((salario_bruto - 1412.00) * 0.09)
    elif salario_bruto <= 4000.03:
        # Valor fixo das faixas anteriores + 12% sobre o que excede
        return (1412.00 * 0.075) + ((2666.68 - 1412.00) * 0.09) + ((salario_bruto - 2666.68) * 0.12)
    elif salario_bruto <= 7786.02:
        # Valor fixo das faixas anteriores + 14% sobre o que excede
        return (1412.00 * 0.075) + ((2666.68 - 1412.00) * 0.09) + ((4000.03 - 2666.68) * 0.12) + ((salario_bruto - 4000.03) * 0.14)
    else:
        # Teto da contribuição
        return 908.85
    
def calcular_ir(base_de_calculo):
    #valor do Imposto de Renda com base no salário (após dedução do INSS).
    if base_de_calculo <= 2259.20:
        return 0.0
    elif base_de_calculo <= 2826.65:
        return (base_de_calculo * 0.075) - 169.44
    elif base_de_calculo <= 3751.05:
        return (base_de_calculo * 0.15) - 381.44
    elif base_de_calculo <= 4664.68:
        return (base_de_calculo * 0.225) - 662.77
    else:
        return (base_de_calculo * 0.275) - 896.00

def cadastrar_funcionario():
    #Entrada de Dados
    while True:
        nome = input('Digite seu nome:')
        if nome.strip():
            break
        else: 
            print(f'ERRO. Campo NOME não pode ficar em branco. Tente novamente')


    while True: 
        try:
            horas_trabalhadas = int(input('Digite o número de horas trabalhadas:'))
            if horas_trabalhadas > 0:
                break
            else:
                print(f'ERRO. Campo HORAS tem que ser maior que zero. Tente novamente')
        except ValueError:
            print("ERRO: Por favor, digite um valor numérico válido.")

    while True:
        try:
            valor_hora = float(input('Digite o valor da hora trabalhada:'))
            if valor_hora > 0:
                break
            else:
                print(f'ERRO. Campo HORA tem que ser maior que zero. Tente novamente')
        except ValueError:
            print("ERRO: Por favor, digite um número inteiro para horas.")


    #Processamento
    salario_bruto = horas_trabalhadas * valor_hora
    inss = calcular_inss(salario_bruto)
    base_ir = salario_bruto - inss
    ir = calcular_ir(base_ir)
    sindicato = salario_bruto * 0.05
    salario_liquido = salario_bruto - ir - inss - sindicato


    #Criando dicionário
    funcionario = {
        'nome': nome,
        'salario_bruto': salario_bruto,
        'ir': ir,
        'inss': inss,
        'sindicato': sindicato,
        'salario_liquido': salario_liquido
    }

    #Adicionando na lista
    funcionarios.append(funcionario)

    print(f'\n Funcionário "{nome}" cadastrado com sucesso!')


def alterar_funcionario():
    print("\n --------------------- Alterar dados funcionário ---------------------'")

    if not funcionarios:
        print("Nenhum funcionário cadastrado para alterar.")
        return

    listar_funcionarios()

    try:
        indice_para_alterar = int(input("\nDigite o NÚMERO do funcionário que você deseja alterar: "))

        if 1 <= indice_para_alterar <= len(funcionarios):
            # O índice real na lista é o número digitado menos 1
            indice_real = indice_para_alterar - 1
            
            print(f"\nEditando dados para: {funcionarios[indice_real]['nome']}")
            print("Por favor, insira os novos dados.")

            # --- REUTILIZANDO TODA A LÓGICA DE VALIDAÇÃO DO CADASTRO ---
            while True:
                nome = input(f'Digite o novo nome do funcionário: ')
                if nome.strip():
                    break
                else:
                    print("ERRO: O nome não pode ficar em branco. Tente novamente.")

            while True:
                try:
                    valor_hora = float(input(f'Digite o novo valor da hora: R$ '))
                    if valor_hora > 0:
                        break
                    else:
                        print("ERRO: O valor da hora deve ser maior que zero.")
                except ValueError:
                    print("ERRO: Por favor, digite um valor numérico válido.")

            while True:
                try:
                    horas_trabalhadas = int(input(f'Digite a nova quantidade de horas trabalhadas: '))
                    if horas_trabalhadas > 0:
                        break
                    else:
                        print("ERRO: A quantidade de horas deve ser maior que zero.")
                except ValueError:
                    print("ERRO: Por favor, digite um número inteiro de horas.")

            # --- REUTILIZANDO TODA A LÓGICA DE CÁLCULO ---
            salario_bruto = valor_hora * horas_trabalhadas
            inss = calcular_inss(salario_bruto)
            base_ir = salario_bruto - inss
            ir = calcular_ir(base_ir)
            sindicato = salario_bruto * 0.05
            salario_liquido = salario_bruto - ir - inss - sindicato

            # --- ATUALIZANDO O DICIONÁRIO DO FUNCIONÁRIO ---
            funcionarios[indice_real]['nome'] = nome
            funcionarios[indice_real]['salario_bruto'] = salario_bruto
            funcionarios[indice_real]['ir'] = ir
            funcionarios[indice_real]['inss'] = inss
            funcionarios[indice_real]['sindicato'] = sindicato
            funcionarios[indice_real]['salario_liquido'] = salario_liquido

            print(f'\n>>> Dados do funcionário "{nome}" alterados com sucesso! <<<')

        else:
            print("ERRO: Número inválido. Por favor, escolha um número da lista.")

    except ValueError:
        print("ERRO: Entrada inválida. Por favor, digite apenas o número.")


def excluir_funcionario():
    print("\n --------------------- Excluir Funcionário ---------------------'")
    
    # Primeiro, verifica se a lista está vazia.
    if not funcionarios:
        print("Nenhum funcionário para excluir.")
        return

    # Se não estiver vazia, mostra a lista para o usuário escolher.
    listar_funcionarios()

    try:
        # Pergunta qual o número do funcionário a ser excluído.
        indice_para_excluir = int(input("\nDigite o NÚMERO do funcionário que você deseja excluir: "))
        
        # Valida se o número digitado está dentro do intervalo da lista.
        if 1 <= indice_para_excluir <= len(funcionarios):
            # Remove o item da lista usando o índice.
            # Subtraímos 1 porque o usuário digita 1, 2, 3... e a lista começa em 0, 1, 2...
            funcionario_removido = funcionarios.pop(indice_para_excluir - 1)
            print(f'\n>>> Funcionário "{funcionario_removido["nome"]}" foi removido com sucesso! <<<')
        else:
            print("ERRO: Número inválido. Por favor, escolha um número da lista.")

    except ValueError:
        print("ERRO: Entrada inválida. Por favor, digite apenas o número.")


def listar_funcionarios():
    print(f' --------------------- Lista de Funcionários Cadastrados ---------------------')
    if not funcionarios:
        print(f'Nenhum funcionário cadastrado ainda.')
        return
    for func in funcionarios:
        print(f' ------------------------------------------------------')
        print(f'Nome:                      {func["nome"]}')
        print(f'Salário Bruto:          R$ {func["salario_bruto"]:.2f}')
        print(f'(-) IR:                 R$ {func["ir"]:.2f}')
        print(f'(-) INSS:               R$ {func["inss"]:.2f}')
        print(f'(-) Sindicato:          R$ {func["sindicato"]:.2f}')
        print(f'(=) Salário Líquido:    R$ {func["salario_liquido"]:.2f}')
        print(f' ------------------------------------------------------')


#Guarda informações na lista
funcionarios = []

#Laço rodar programa sem parar
while True:
    #criação de menu
    print(f'\n++++++++++ Sistema de folha de pagamento ++++++++++')
    print(f'1 - Cadastrar Funcionário')
    print(f'2 - Alterar Funcionário')
    print(f'3 - Excluir Funcionário')
    print(f'4 - Listar Funcionários')
    print(f'5 - Sair')

    #Usuário deve escolher opção
    opcao = input(f'Digite a opção desejada: ')


#Escolha do usuário

    if opcao == '1':
        cadastrar_funcionario()

    elif opcao == '2':
        alterar_funcionario()

    elif opcao == '3':
        excluir_funcionario()

    elif opcao =='4':
        listar_funcionarios()

    elif opcao =='5':
        print('Saindo do programa...')
        break

    else:
        print(f'Opção Inválida, por favor escolha uma opção de 1 a 5.')