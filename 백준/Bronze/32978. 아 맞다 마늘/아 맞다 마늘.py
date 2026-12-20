n = int(input())


ingredients = input().split()
selected_ingredients = input().split()



unused_ingredients = list(set(ingredients) - set(selected_ingredients))


print(unused_ingredients[0])