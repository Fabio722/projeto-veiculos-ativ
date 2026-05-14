import sqlite3 as conector 

def inicializar_banco():
    """Cria a tabela se ela nao ixestir """
    try:
        conexao = conector.connect("gestao_veiculos.db")
        cursor = conexao.cursor()
        
        # Criação Automática da tabela
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Pessoa (
                cpf TEXT PRIMARY KEY,
                nome TEXT NOT NULL,
                nascimento TEXT
            );
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Veiculo (
                placa TEXT PRIMARY KEY,
                cor TEXT NOT NULL,
                cpf_proprietario TEXT NOT NULL,
                FOREIGN KEY (cpf_proprietario) REFERENCES Pessoa(cpf)
            );
        """)
        
        conexao.commit()
        return conexao
    except conector.Error as e:
        print(f"Erro ao conectar/criar tabelas: {e}")
        return None

def cadastrar_pessoa(conexao):
    print("\n--- Cadastro de Pessoa ---")
    cpf = input("CPF: ")
    nome = input("Nome: ")
    nascimento = input("Data de Nascimento (DD/MM/AAAA): ")
    
    try:
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO Pessoa (cpf, nome, nascimento) VALUES (?, ?, ?)", (cpf, nome, nascimento))
        conexao.commit()
        print("Pessoa cadastrada com sucesso!")
    except conector.IntegrityError:
        print("Erro: Este CPF já está cadastrado.")

def cadastrar_veiculo(conexao):
    print("\n--- Cadastro de Veículo ---")
    placa = input("Placa: ")
    cor = input("Cor: ")
    cpf_dono = input("CPF do Proprietário: ")
    
    try:
        cursor = conexao.cursor()
        # O SQLite exige 'PRAGMA foreign_keys = ON' para validar FKs em tempo real
        cursor.execute("PRAGMA foreign_keys = ON") 
        cursor.execute("INSERT INTO Veiculo (placa, cor, cpf_proprietario) VALUES (?, ?, ?)", (placa, cor, cpf_dono))
        conexao.commit()
        print("Veículo cadastrado com sucesso!")
    except conector.IntegrityError as e:
        print(f"Erro de Integridade: Verifique se a placa já existe ou se o CPF está correto.")

def listar_relatorio(conexao):
    print("\n--- Relatório de Veículos e Proprietários ---")
    print(f"{'Nome do Proprietário':<40} | {'Placa':<10} | {'Cor':<10}")
    print("-" * 45)
    
    try:
        cursor = conexao.cursor()
        # Consulta Relacional com JOIN
        query = """
            SELECT P.nome, V.placa, V.cor 
            FROM Pessoa P
            INNER JOIN Veiculo V ON P.cpf = V.cpf_proprietario
        """
        cursor.execute(query)
        for linha in cursor.fetchall():
            print(f"{linha[0]:<20} | {linha[1]:<10} | {linha[2]:<10}")
    except conector.Error as e:
        print(f"Erro ao gerar relatório: {e}")

def main():
    conexao = inicializar_banco()
    if not conexao:
        return

    while True:
        print("\n=== SISTEMA DE GESTÃO (RAD) ===")
        print("1. Cadastrar Pessoa")
        print("2. Cadastrar Veículo")
        print("3. Listar Relatório")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_pessoa(conexao)
        elif opcao == '2':
            cadastrar_veiculo(conexao)
        elif opcao == '3':
            listar_relatorio(conexao)
        elif opcao == '4':
            print("Encerrando aplicação...")
            conexao.close()
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()

    

