class Fruit:
    def __init__(self, name, shape, taste, color):
        self.name= name
        self.shape= shape
        self.color= color
        self.taste= taste
    def display(self):
        print(f"Hello!\n  I am {self.name}, I am also, {self.shape}, I taste {self.taste}, and I'm the color {self.color}!")
watermelon= Fruit('Watermelon', 'Oval','refreshing and sweet',  'green on the outside and red on the inside' )
print(watermelon)
watermelon.display()
watermelon.taste= 'juicy and sweet'
watermelon.display()