class Food:
    def __init__(self,name,price,category,ingredients):
        self.name = name
        self.price = price
        self.category = category
        self.ingredients = ingredients
    
    def __str__(self):
        return f"{self.name} - ${self.price:.2f} ({self.category})"

class Menu:
    def __init__(self):
        self.foods = [
            Food("Pizza", 10.99, "Main Course", ["Dough", "Tomato Sauce", "Cheese"]),
            Food("Burger", 8.99, "Main Course", ["Bun", "Beef Patty", "Lettuce", "Tomato"]),
            Food("Salad", 6.99, "Appetizer", ["Lettuce", "Tomato", "Cucumber", "Dressing"]),
            Food("Pasta", 12.99, "Main Course", ["Pasta", "Tomato Sauce", "Parmesan Cheese"]),
            Food("Ice Cream", 4.99, "Dessert", ["Milk", "Sugar", "Flavoring"]),
            Food("Sushi", 14.99, "Main Course", ["Rice", "Fish", "Seaweed"]),
            Food("Tacos", 9.99, "Main Course", ["Tortilla", "Beef", "Lettuce", "Cheese"]),
            Food("Soup", 5.99, "Appetizer", ["Broth", "Vegetables", "Meat"]),
            Food("Steak", 19.99, "Main Course", ["Beef", "Salt", "Pepper"]),
            Food("Cake", 6.99, "Dessert", ["Flour", "Sugar", "Eggs"])
        ]

    def add_food(self,food):
        self.foods.append(food)

    def get_foods(self):
        return self.foods
    
    def __str__(self):
        return "\n".join([str(food) for food in self.foods])
    
print(Menu())