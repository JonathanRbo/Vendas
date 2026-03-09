import mysql.connector

# =============================================
#  CONFIGURAÇÃO DO BANCO DE DADOS
#  Mude a senha abaixo se o seu MySQL tiver senha
# =============================================
SENHA = ""  # <-- coloque sua senha aqui entre as aspas

# --- Conectar no MySQL e criar o banco + tabelas ---
conexao = mysql.connector.connect(host="localhost", user="root", password=SENHA)
cursor = conexao.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS vendas_db")
cursor.execute("USE vendas_db")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100),
        preco DECIMAL(10,2)
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        produto_id INT,
        quantidade INT,
        total DECIMAL(10,2),
        data_venda DATETIME DEFAULT CURRENT_TIMESTAMP
    )
""")

conexao.commit()
cursor.close()
conexao.close()

print("Banco de dados pronto!\n")


# =============================================
#  FUNÇÕES DO SISTEMA
# =============================================

# Função auxiliar para abrir conexão com o banco
def conectar():
    return mysql.connector.connect(
        host="localhost", user="root", password=SENHA, database="vendas_db"
    )


# --- 1. Cadastrar produto ---
def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = input("Preço: ")

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO produtos (nome, preco) VALUES (%s, %s)", (nome, preco))
    conexao.commit()
    cursor.close()
    conexao.close()

    print(f"Produto '{nome}' cadastrado!\n")


# --- 2. Listar produtos ---
def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, preco FROM produtos")
    produtos = cursor.fetchall()
    cursor.close()
    conexao.close()

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.\n")
        return

    print("\n--- PRODUTOS ---")
    for produto in produtos:
        id = produto[0]
        nome = produto[1]
        preco = produto[2]
        print(f"  ID: {id} | {nome} | R${preco:.2f}")
    print()


# --- 3. Registrar venda ---
def registrar_venda():
    # Mostra os produtos primeiro
    listar_produtos()

    produto_id = input("ID do produto: ")
    quantidade = input("Quantidade: ")

    # Busca o preço do produto
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT nome, preco FROM produtos WHERE id = %s", (produto_id,))
    produto = cursor.fetchone()

    if produto is None:
        print("Produto não encontrado.\n")
        cursor.close()
        conexao.close()
        return

    nome = produto[0]
    preco = produto[1]
    total = float(preco) * int(quantidade)

    # Salva a venda
    cursor.execute(
        "INSERT INTO vendas (produto_id, quantidade, total) VALUES (%s, %s, %s)",
        (produto_id, quantidade, total),
    )
    conexao.commit()
    cursor.close()
    conexao.close()

    print(f"Venda registrada: {quantidade}x {nome} = R${total:.2f}\n")


# --- 4. Listar vendas ---
def listar_vendas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT v.id, p.nome, v.quantidade, v.total, v.data_venda
        FROM vendas v, produtos p
        WHERE v.produto_id = p.id
        ORDER BY v.data_venda DESC
    """)
    vendas = cursor.fetchall()
    cursor.close()
    conexao.close()

    if len(vendas) == 0:
        print("Nenhuma venda registrada.\n")
        return

    print("\n--- VENDAS ---")
    for venda in vendas:
        id = venda[0]
        nome = venda[1]
        qtd = venda[2]
        total = venda[3]
        data = venda[4]
        print(f"  #{id} | {nome} | {qtd} unid. | R${total:.2f} | {data}")
    print()


# --- 5. Resumo ---
def resumo_vendas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT SUM(total) FROM vendas")
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()

    total_geral = resultado[0]
    if total_geral is None:
        total_geral = 0

    print(f"\nTotal geral de vendas: R${total_geral:.2f}\n")


# =============================================
#  MENU PRINCIPAL
# =============================================
while True:
    print("======= SISTEMA DE VENDAS =======")
    print("  1 - Cadastrar produto")
    print("  2 - Listar produtos")
    print("  3 - Registrar venda")
    print("  4 - Listar vendas")
    print("  5 - Resumo de vendas")
    print("  0 - Sair")
    print("=================================")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        registrar_venda()
    elif opcao == "4":
        listar_vendas()
    elif opcao == "5":
        resumo_vendas()
    elif opcao == "0":
        print("Até logo!")
        break
    else:
        print("Opção inválida.\n")
