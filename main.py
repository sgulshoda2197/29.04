
# 5-m
class Telefon:
    def __init__(self,model):
        self.model = model

    def info(self):
        print(f'model:{self.model}')

class  Smartfon(Telefon):
    def __init__(self, model, xotira):
        super().__init__(model)
        self.xotira = xotira

    def info(self):
        super().info()
        print(f'xotira:{self.xotira}')

x = Telefon('iphone')
x.info()

print('-------')

s1 = Smartfon('iphone 14','256GB')
s1.info()




# 6-m
class SHaxs:
    def __init__(self,ism):
        self.ism = ism

    def salom(self):
        print(f'ism:{self.ism}')

class Oqituvchi(SHaxs):
    def __init__(self, ism, fan):
        super().__init__(ism)
        self.fan = fan

    def salom(self):
        super().salom()
        print(f'fan:{self.fan}')


x = SHaxs('salom,men Dilnoza')
x.salom()

print('-----')

o1 =  Oqituvchi('men Dilnoza','Matematika')
o1.salom()


# 7-m
class Kitob:
    def __init__(self,nomi):
        self.nomi = nomi

    def info(self):
        print(f'nomi:{self.nomi}')

class Darslik(Kitob):
    def __init__(self, nomi, fan):
        super().__init__(nomi)
        self.fan = fan

    def info(self):
        super().info()
        print(f'fan:{self.fan}')

k1 = Kitob('Algebra')
k1.info()

print('----')

d1 = Darslik("Algebra",'matematika')
d1.info()


# 8-m
class Avto:
    def __init__(self,nomi):
        self.nomi = nomi

    def yurish(self):
        print(f'nomi:{self.nomi}')

class ElektroAvto(Avto):
    def __init__(self, nomi, quvvat):
        super().__init__(nomi)
        self.quvvat = quvvat

    def yurish(self):
        super().yurish()
        print(f'quvvat:{self.quvvat}')

a1 = Avto('Tesla')
a1.yurish()

print('---')

e1 =ElektroAvto('Tesla','100kW')
e1.yurish()


# 9-m
class Kompyuter:
    def __init__(self,cpu):
        self.cpu = cpu

    def info(self):
        print(f'cpu:{self.cpu}')

class Noutbuk(Kompyuter):
    def __init__(self, cpu, batareya):
        super().__init__(cpu)
        self.batareya = batareya

    def info(self):
        super().info()
        print(f'batareya:{self.batareya}')

k1 = Kompyuter('i7')
k1.info()

print('-----')
n1 = Noutbuk('i7','5 soat')
n1.info()


# 10-m
class oyinchi:
    def __init__(self,ism):
        self.ism = ism

    def info(self):
        print(f'ism:{self.ism}')


class ProOyinchi(oyinchi):
    def __init__(self, ism, reyting):
        super().__init__(ism)
        self.reyting = reyting

    def   info(self):
        super().info()
        print(f'reyting:{self.reyting}')

o1 = oyinchi('Ali')
o1.info()
print('------')
p1 = ProOyinchi('Ali',2500)
p1.info()
