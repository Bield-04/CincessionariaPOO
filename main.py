import classes

def gerar_carro():
    placa = input("Digite a placa do carro: ")
    modelo = input("Digite o modelo do carro: ")
    ano = input("Digite o ano do carro: ")
    cor = input("Digite a cor do carro: ")
    marca = input("Digite a marca do carro: ")

    carro = classes.Veiculo(placa, modelo, ano, cor, marca)
    return carro

escolha = input("Deseja gerar um carro? (s/n): ")

if escolha.lower() == 's':

    carro_gerado = gerar_carro()

    print("\nInformações do carro gerado:")

    carro_gerado.exibir_informacoes()

else:
    print("Nenhum carro foi gerado.")
