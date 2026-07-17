class Shopping_Cart():
    def __init__(self,name):
        self.name = name
        self.products = []
    def shop(self):
        pl = []
        er = int(input("How Many Your Products: "))
        i = 0
        while True:
            x = input("please Enter Your Product: ")
            i += 1
            self.products.append(x)
            if i == er:
                break
    def __str__(self): 
        return f"{self.name} your shopping cart: {self.products}"
        

name1 = input("Enter Your Name: ")
temp = Shopping_Cart(name1)
temp.shop()
print(temp.__str__())
            
        
