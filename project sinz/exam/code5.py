class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print("Product Name:", self.name)
        print("Price:", self.price)

# Create object
p1 = Product("Laptop", 50000)

# Save to file
file = open("product.txt", "w")
file.write(p1.name + "," + str(p1.price))
file.close()

# Read from file
file = open("product.txt", "r")
data = file.read()
file.close()

name, price = data.split(",")

# Display
p2 = Product(name, int(price))
p2.display()
