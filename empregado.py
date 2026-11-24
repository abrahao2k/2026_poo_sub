class Empregado:
    
    nome = ""
    
    salario = 0
    
    def setNome(self, nome):
        self.nome = nome
    
    def getNome(self):
        return self.nome
    
    def setSalario(self, salario):
        if salario >= 0 :
            self.salario = salario
        else:
            self.salario = salario * -1
    
    def getSalario(self):
        return self.salario
    
    def info(self):
        print("\nNome:", self.nome)
        print("Salário:", self.salario)

###############################################################

emp1 = Empregado()
emp1.setNome("João")
emp1.setSalario(5000)
emp1.info()
        
###############################################################        

class Gerente(Empregado):

    departamento = ""
    
    def setDepartamento(self, departamento):
        self.departamento = departamento
    
    def getDepartamento(self):
        return self.departamento
    
    def __init__(self, nome, salario, departamento):
        self.nome = nome
        self.salario = salario
        self.departamento = departamento
    
    def info(self):
        super().info()
        print("Departamento:", self.departamento)
        
###############################################################

ger1 = Gerente("Marisa",8000,"Vendas")
ger1.info()