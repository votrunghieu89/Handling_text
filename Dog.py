from Animal import Animal
class Dog(Animal):
    def __init__(self,name,hair_color,eye,weight,length):
        super().__init__(name,hair_color,eye)
        self.__weight = weight
        self.__length = length

    @property
    def getWeight(self):
        return self.__weight
    @property
    def getLength(self):
        return self.__length
    def make_sound(self):
        super().make_sound()  # Gọi logic lớp cha
        print("Gâu Gâu")

def __str__(self):
        return f"Dog(name={self.getName}, hair_color={self.getHair_color}, eye={self.getEye}, weight={self.getWeight}, length={self.getLength})"

dog = Dog("Buddy","Brown","Black",40,15)
dog.make_sound()