class Departamento:
    def __init__(self, nome, codigo, quantd_funcio):
        self.nome = nome
        self.codigo = codigo
        self.quantd_funcio = quantd_funcio

    def __str__(self):
        return (f'Departamento: {self.nome} \nCódigo do departamento: {self.codigo} | '
                f'Quantidade de funcionárioSs: {self.quantd_funcio}')