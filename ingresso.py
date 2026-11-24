class Ingresso:
    
    valor = 10
    
    def info(self):
        print("Valor:", self.valor)

######################################
        
class IngressoVip(Ingresso):
    
    valor_adicional = 25
    
    def info(self):
        print("Valor VIP:",
              self.valor +
              self.valor_adicional)


circo_vip = IngressoVip()
circo_vip.info()
    
        
        
        
'''        
circo = Ingresso()
circo.info()

cinema = Ingresso()
cinema.valor = 20

cinema.info()
'''