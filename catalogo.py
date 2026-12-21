
# ==========================================
# CATALOGO ELETRO+
# ==========================================

produtos = [
    {"codigo": "001", "nome": "Air Fryer", "valor_unitario": 300.00, "estoque_disponivel": 25, "categoria": "Eletrodomésticos"},
    {"codigo": "002", "nome": "Fone Bluetooth", "valor_unitario": 130.00, "estoque_disponivel": 60, "categoria": "Acessórios"},
    {"codigo": "003", "nome": "Smart TV 50", "valor_unitario": 2200.00, "estoque_disponivel": 12, "categoria": "Eletrônicos"},
    {"codigo": "004", "nome": "Notebook", "valor_unitario": 3500.00, "estoque_disponivel": 8, "categoria": "Informática"},
    {"codigo": "005", "nome": "Liquidificador", "valor_unitario": 180.00, "estoque_disponivel": 30, "categoria": "Eletrodomésticos"},
    {"codigo": "006", "nome": "Mouse sem fio", "valor_unitario": 85.00, "estoque_disponivel": 45, "categoria": "Informática"},
    {"codigo": "007", "nome": "Caixa de som", "valor_unitario": 250.00, "estoque_disponivel": 20, "categoria": "Acessórios"},
    {"codigo": "008", "nome": "Smartphone", "valor_unitario": 1800.00, "estoque_disponivel": 15, "categoria": "Eletrônicos"},
    {"codigo": "009", "nome": "Micro-ondas", "valor_unitario": 650.00, "estoque_disponivel": 10, "categoria": "Eletrodomésticos"},
    {"codigo": "010", "nome": "Teclado mecânico", "valor_unitario": 220.00, "estoque_disponivel": 18, "categoria": "Informática"}
]

categorias = [
    "Eletrodomésticos",
    "Acessórios",
    "Eletrônicos",
    "Informática"
]


# ==========================================
# FUNÇÕES DE VALIDAÇÃO
# ==========================================

def buscar_por_codigo(codigo):
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
    return None


def validar_codigo():
    codigo = input("Digite o código: ")

    while buscar_por_codigo(codigo) is not None:
        print("Código já cadastrado!")
        codigo = input("Digite outro código: ")

    return codigo


def validar_nome():
    nome = input("Digite o nome do produto: ")
    while nome.strip() == "":
        print("O nome não pode ficar vazio.")
        nome = input("Digite o nome do produto: ")
    return nome


def validar_preco():
    preco = float(input("Digite o valor unitário: R$"))
    while preco <= 0:
        print("O preço deve ser maior que zero.")
        preco = float(input("Digite o valor unitário: R$"))
    return preco


def validar_estoque():
    estoque = int(input("Digite a quantidade em estoque: "))
    while estoque < 0:
        print("O estoque não pode ser negativo.")
        estoque = int(input("Digite a quantidade em estoque: "))
    return estoque


def validar_categoria():
    print("\nCategorias disponíveis:")
    for categoria in categorias:
        print("-", categoria)

    categoria = input("Digite a categoria: ")
    while categoria not in categorias:
        print("Categoria inválida!")
        categoria = input("Digite novamente a categoria: ")
    return categoria


# ==========================================
# CADASTRO DE PRODUTOS
# ==========================================

def cadastrar_produto():
    codigo = validar_codigo()
    nome = validar_nome()
    preco = validar_preco()
    estoque = validar_estoque()
    categoria = validar_categoria()

    novo_produto = {
        "codigo": codigo,
        "nome": nome,
        "valor_unitario": preco,
        "estoque_disponivel": estoque,
        "categoria": categoria
    }

    produtos.append(novo_produto)
    print("\nProduto cadastrado com sucesso!")


# ==========================================
# LISTAGEM DE PRODUTOS
# ==========================================

def exibir_produto(produto):
    print("-" * 40)
    print("Código:", produto["codigo"])
    print("Nome:", produto["nome"])
    print("Preço: R$", produto["valor_unitario"])
    print("Estoque:", produto["estoque_disponivel"])
    print("Categoria:", produto["categoria"])


def listar_produtos():
    if len(produtos) == 0:
        print("Não existem produtos cadastrados.")
        return

    print("\n========== PRODUTOS CADASTRADOS ==========")
    for produto in produtos:
        exibir_produto(produto)
    print("-" * 40)


# ==========================================
# BUSCA DE PRODUTOS
# ==========================================

def buscar_por_nome(nome):
    encontrado = False
    nome = nome.strip()

    if nome == "":
        print("Digite um nome para realizar a busca.")
        return

    for produto in produtos:
        if nome.lower() in produto["nome"].lower():
            exibir_produto(produto)
            encontrado = True

    if not encontrado:
        print("Nenhum produto encontrado.")


def buscar_produtos():
    print("\n1 - Buscar por código")
    print("2 - Buscar por parte do nome")
    opcao = input("Escolha o tipo de busca: ")

    if opcao == "1":
        codigo = input("Digite o código: ")
        produto = buscar_por_codigo(codigo)

        if produto is None:
            print("Produto não encontrado.")
        else:
            exibir_produto(produto)

    elif opcao == "2":
        nome = input("Digite o nome ou parte do nome: ")
        buscar_por_nome(nome)
    else:
        print("Opção inválida!")


# ==========================================
# REMOÇÃO DE PRODUTOS
# ==========================================

def remover_produto():
    codigo = input("Digite o código do produto: ")
    produto = buscar_por_codigo(codigo)

    if produto is None:
        print("Produto não encontrado.")
        return

    exibir_produto(produto)
    confirmacao = input("Deseja remover? (S/N): ")

    if confirmacao.upper() == "S":
        produtos.remove(produto)
        print("Produto removido com sucesso!")
    else:
        print("Remoção cancelada.")


# ==========================================
# RELATÓRIO DE ESTOQUE
# ==========================================

def relatorio_estoque():
    total_categoria = {}

    for categoria in categorias:
        total_categoria[categoria] = 0

    for produto in produtos:
        valor = produto["valor_unitario"] * produto["estoque_disponivel"]
        categoria = produto["categoria"]
        total_categoria[categoria] += valor

    valor_total = 0
    print("\n========== RELATÓRIO DE ESTOQUE ==========")

    for categoria in total_categoria:
        valor = total_categoria[categoria]
        print(categoria, ": R$", round(valor, 2))
        valor_total += valor

    print("-" * 40)
    print("Valor total do estoque: R$", round(valor_total, 2))


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu():
    print("\n========== CATALOGO ELETRO+ ==========")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produtos")
    print("4 - Remover produto")
    print("5 - Relatório de estoque")
    print("6 - Sair")
    print("=" * 38)

    return input("Escolha uma opção: ")


def main():
    escolha = ""

    while escolha != "6":
        escolha = menu()

        if escolha == "1":
            cadastrar_produto()
        elif escolha == "2":
            listar_produtos()
        elif escolha == "3":
            buscar_produtos()
        elif escolha == "4":
            remover_produto()
        elif escolha == "5":
            relatorio_estoque()
        elif escolha == "6":
            print("Encerrando o programa...")
        else:
            print("Selecione uma opção válida!")


main()
