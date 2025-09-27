class Funcionario:
    def __init__(self, nome, matricula, cargo, salario, data_admissao, departamento):
        self.nome = nome
        self.matricula = matricula
        self.cargo = cargo
        self.departamento = departamento
        self.salario = salario
        self.data_admissao = data_admissao
        

    def __str__(self):
        return (f'Funcionário: {self.nome} | Matrícula: {self.matricula} \n'
                f'Cargo: {self.cargo} | Departamento: {self.departamento.nome} \nSalário: R${self.salario:.2f} | '
                f'Data de admissão: {self.data_admissao}')