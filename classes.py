class Veiculo:
    def __init__(self, placa, modelo, ano, cor, marca):
        self.placa = placa
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
        self.marca = marca

    def exibir_informacoes(self):

        print(f"Placa: {self.placa}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")
        print(f"Cor: {self.cor}")
        print(f"Marca: {self.marca}")
    