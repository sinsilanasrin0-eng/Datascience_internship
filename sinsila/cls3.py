class vehicle:
    engine_capacity="0HP"
    no_tyres=0
    def set_engine_capacity(self,ec,ty):
        self.engine_capacity=ec
        self.no_tyres=ty
class car(vehicle):
    brand="No Brand"
    def set_brand(self,brand_name):
        self.brand=brand_name
    def display_car(self):
        print(self.engine_capacity)
        print(self.no_tyres)
        print(self.brand)
maruthi=car()
maruthi.set_engine_capacity('900HP',4)
maruthi.set_brand('Suzuki')
maruthi.display_car()