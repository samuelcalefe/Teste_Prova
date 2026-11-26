# Aqui vou desenvolver meu código de teste para a revisão.

# Lista (array) global que funcionará como banco de dados em memória
motores = []
proximo_id = 1


def cadastrar_motor():
    global proximo_id
    print("\n--- CADASTRAR NOVO MOTOR ---")

    modelo = input("Modelo/Código do motor: ").strip()
    fabricante = input("Fabricante (ex: WEG, Siemens): ").strip()

    # Validação simples para garantir que potência e tensão sejam números
    while True:
        try:
            potencia_cv = float(input("Potência (em CV): ").replace(",", "."))
            tensao_v = int(input("Tensão nominal (em Volts): "))
            break
        except ValueError:
            print("Erro: Digite apenas valores numéricos para potência e tensão.")

    motor = {
        "id": proximo_id,
        "modelo": modelo,
        "fabricante": fabricante,
        "potencia_cv": potencia_cv,
        "tensao_v": tensao_v,
    }

    motores.append(motor)
    proximo_id += 1
    print(f"Sucesso! Motor '{modelo}' cadastrado com ID {motor['id']}.")


def listar_motores():
    print("\n--- LISTA DE MOTORES CADASTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(
            f"ID: {m['id']} | Modelo: {m['modelo']} | Fabricante: {m['fabricante']} | "
            f"Potência: {m['potencia_cv']} CV | Tensão: {m['tensao_v']}V"
        )


def buscar_motor():
    print("\n--- BUSCAR MOTOR ---")
    termo = input("Digite o modelo ou fabricante para buscar: ").strip().lower()

    encontrados = [
        m
        for m in motores
        if termo in m["modelo"].lower() or termo in m["fabricante"].lower()
    ]

    if not encontrados:
        print("Nenhum motor encontrado com esse critério.")
        return

    for m in encontrados:
        print(
            f"ID: {m['id']} | Modelo: {m['modelo']} | Fabricante: {m['fabricante']} | "
            f"Potência: {m['potencia_cv']} CV | Tensão: {m['tensao_v']}V"
        )


def remover_motor():
    print("\n--- REMOVER MOTOR ---")
    listar_motores()
    if not motores:
        return

    try:
        id_remover = int(input("\nDigite o ID do motor que deseja remover: "))
    except ValueError:
        print("ID inválido.")
        return

    for i, m in enumerate(motores):
        if m["id"] == id_remover:
            removido = motores.pop(i)
            print(f"Motor '{removido['modelo']}' (ID {id_remover}) removido com sucesso!")
            return

    print("Motor com o ID informado não foi encontrado.")


def exibir_menu():
    print("\n==============================")
    print("  SISTEMA DE CADASTRO DE MOTORES")
    print("==============================")
    print("1. Cadastrar motor")
    print("2. Listar todos os motores")
    print("3. Buscar motor")
    print("4. Remover motor")
    print("0. Sair")
    print("==============================")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_motor()
        elif opcao == "2":
            listar_motores()
        elif opcao == "3":
            buscar_motor()
        elif opcao == "4":
            remover_motor()
        elif opcao == "0":
            print("Encerrando o sistema de testes...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()