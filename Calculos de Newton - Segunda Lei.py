def calcular_forca(massa, aceleracao):
    return massa * aceleracao

def calcular_massa(forca, aceleracao):
    if aceleracao == 0:
        return "Erro: aceleração não pode ser zero"
    return forca / aceleracao

def calcular_aceleracao(forca, massa):
    if massa == 0:
        return "Erro: massa não pode ser zero"
    return forca / massa

while True:
    print("\n=== Calculadora de Newton ===")
    print("1. Calcular Força (F = m * a)")
    print("2. Calcular Massa (m = F / a)")
    print("3. Calcular Aceleração (a = F / m)")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == '4':
        print("Encerrando...")
        break

    if opcao == '1':
        m = float(input("Digite a massa (kg): "))
        a = float(input("Digite a aceleração (m/s²): "))
        print("Força =", calcular_forca(m, a), "N")

    elif opcao == '2':
        f = float(input("Digite a força (N): "))
        a = float(input("Digite a aceleração (m/s²): "))
        print("Massa =", calcular_massa(f, a), "kg")

    elif opcao == '3':
        f = float(input("Digite a força (N): "))
        m = float(input("Digite a massa (kg): "))
        print("Aceleração =", calcular_aceleracao(f, m), "m/s²")

    else:
        print("Opção inválida!")