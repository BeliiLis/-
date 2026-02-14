def read_cook_book(filename: str) -> dict:
    cook_book = {}
    
    with open(filename, 'r', encoding='utf-8') as file:
        while True:
            # Читаем название блюда
            dish_name = file.readline().strip()
            if not dish_name:
                break  # Конец файла
            
            # Читаем количество ингредиентов
            ingredient_count = int(file.readline().strip())
            
            # Читаем ингредиенты
            ingredients = []
            for _ in range(ingredient_count):
                ingredient_line = file.readline().strip()
                parts = [part.strip() for part in ingredient_line.split('|')]
                
                ingredient = {
                    'Ингредиент': parts[0],
                    'Количество': int(parts[1]),
                    'Единица': parts[2]
                }
                ingredients.append(ingredient)
            
            cook_book[dish_name] = ingredients
            
            # Пропускаем пустую строку между рецептами
            file.readline()
    
    return cook_book

if __name__ == "__main__":
    cook_book = read_cook_book('recipes.txt')
    print("cook_book = {")
    for dish, ingredients in cook_book.items():
        print(f"  '{dish}': [")
        for ing in ingredients:
            print(f"    {ing},")
        print("  ],")
    print("}")