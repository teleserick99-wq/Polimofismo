class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base


class Gerente(Funcionario):
    def __init__(self, nome, salario_base, bonus):
        super().__init__(nome, salario_base)
        self.bonus = bonus

    def calcular_salario(self):
        salario = self.salario_base + self.bonus
        print("%s: salario = %s (base %s + bonus %s)" % (self.nome, salario, self.salario_base, self.bonus))


class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario_base, hora_extra, valor_hora):
        super().__init__(nome, salario_base)
        self.hora_extra = hora_extra
        self.valor_hora = valor_hora

    def calcular_salario(self):
        salario = self.salario_base + (self.hora_extra * self.valor_hora)
        print("%s: salario = %s (base %s + %s hora extra x %s)" % (self.nome, salario, self.salario_base, self.hora_extra, self.valor_hora))


class Estagiario(Funcionario):
    def __init__(self, nome, salario_base, bolsa_auxilio):
        super().__init__(nome, salario_base)
        self.bolsa_auxilio = bolsa_auxilio

    def calcular_salario(self):
        salario = self.salario_base + self.bolsa_auxilio
        print("%s: salário = %s (base %s + bolsa %s)" % (self.nome, salario, self.salario_base, self.bolsa_auxilio))


g = Gerente("Arthur", 6500, 200)
d = Desenvolvedor("Ana", 4150, 20, 80)
e = Estagiario("Joao", 1800, 500)

g.calcular_salario()
d.calcular_salario()
e.calcular_salario()

