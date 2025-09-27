class Empresa:

    def __init__(self, nome, cnpj, endereco, telefone):
        self.nome = nome
        self.cnpj = cnpj
        self.endereco = endereco
        self.telefone = telefone
        self.departamentos = []
        self.funcionarios = []

    def adicionar_departamento(self, departamento):
        self.departamentos.append(departamento)

    def adicionar_funcionario(self, funcionario):
        self.funcionarios.append(funcionario)

    def __str__(self):
        return (f'Empresa: {self.nome}, \nCNPJ: {self.cnpj},'
                f'\nEndereço: {self.endereco}, \nTelefone: {self.telefone}')

