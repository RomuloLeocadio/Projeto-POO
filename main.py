from empresa import Empresa
from departamento import Departamento
from funcionario import Funcionario



def main():
    #Criando a empresa
    empresa = Empresa(
        nome = ('Tech Solutions'),
        cnpj = ('01.100.100/0001/10'),
        endereco = ('Rua da paz, 123, centro - Recife-PE'),
        telefone = ('(81. 9988-7766)')
    )

    #Criando os departamentos
    dep1 = Departamento('Desenvolvimento', '001', 1)
    dep2 = Departamento('Infraestrutura', '002', 1)

    empresa.adicionar_departamento(dep1)
    empresa.adicionar_departamento(dep2)

    #Criando funcionários
    func1 = Funcionario('Romulo', 'F01', 'Desenvolvedor', 2500, '01/09/2025', dep1)
    func2 = Funcionario('Viviane', 'F02', 'Analista de redes', 3000, '02/05/2024', dep2)

    empresa.adicionar_funcionario(func1)
    empresa.adicionar_funcionario(func2)

    #Exibindo informações
    print('\n   -- Empresa --')
    print(empresa)

    print('\n   -- Departamentos --')
    for depart in empresa.departamentos:
        print(depart)
        print()

    print('\n   -- Funcionários --')
    for fun in empresa.funcionarios:
        print(fun)
        print()



if __name__ == "__main__":
    main()
    

