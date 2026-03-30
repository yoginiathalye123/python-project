class car:
    wheels = 4

    def _init_(self,brand,model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels")
obj = car ("toyota","Mahindra")
obj.display_info()