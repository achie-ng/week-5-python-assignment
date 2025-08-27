
class Smartphone:
    def _init_(self, brand, model, price):
        self.__brand = brand       
        self.__model = model       
        self.__price = price       
    
    
    def get_brand(self):
        return self.__brand
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")
    def show_details(self):
        print(f"Smartphone: {self._brand} {self.model}, Price: ${self._price}")
    def make_call(self, number):
        print(f"Calling {number} from {self._brand} {self._model}...")
class GamingSmartphone(Smartphone):
    def _init_(self, brand, model, price, gpu):
        super()._init_(brand, model, price) 
        self.gpu = gpu
    def make_call(self, number):
        print(f"Making a gaming-optimized call to {number} with high performance!")
    def play_game(self, game_name):
        print(f"Playing {game_name} on GPU: {self.gpu}")
phone1 = Smartphone("Samsung", "Galaxy S23", 799)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 999, "Adreno 730")
phone1.show_details()
phone2.show_details()
phone1.set_price(850)
phone1.make_call("0780140725")
phone2.make_call("0728140725")
phone2.play_game("Genshin Impact")