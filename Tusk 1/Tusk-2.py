def get_shop_list_by_dishes(cook_book: dict, dishes: list, person_count: int) -> dict:
    shop_list = {}
    
    for dish_name in dishes:
        if dish_name not in cook_book:
            raise ValueError(f"Блюдо '{dish_name}' отсутствует в книге рецептов")
        
        for ingredient in cook_book[dish_name]:
            name = ingredient['ingredient_name']
            
            if name in shop_list:
                shop_list[name]['количество'] += ingredient['количество'] * person_count
            else:
                shop_list[name] = {
                    'единица': ingredient['единица'],
                    'количество': ingredient['количество'] * person_count
                }
    
    return shop_list


if __name__ == "__main__":
    cook_book = {
        'Омлет': [
            {'ingredient_name': 'Яйцо', 'количество': 2, 'единица': 'шт'},
            {'ingredient_name': 'Молоко', 'количество': 100, 'единица': 'мл'},
            {'ingredient_name': 'Помидор', 'количество': 2, 'единица': 'шт'}
        ],
        'Запеченный картофель': [
            {'ingredient_name': 'Картофель', 'количество': 1, 'единица': 'кг'},
            {'ingredient_name': 'Чеснок', 'количество': 3, 'единица': 'зубч'},
            {'ingredient_name': 'Сыр гауда', 'количество': 100, 'единица': 'г'}
        ]
    }
    
    shop_list = get_shop_list_by_dishes(cook_book, ['Запеченный картофель', 'Омлет'], 2)
    
    print("Список покупок:")
    for ingredient, details in sorted(shop_list.items()):
        print(f"  '{ingredient}': {details}")