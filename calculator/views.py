from django.http import Http404
from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}


def recipe_view(request, recipe_name):
    # Если рецепта нет в словаре, возвращаем страницу 404 (Not Found)
    if recipe_name not in DATA:
        raise Http404("Рецепт не найден")

    # Получаем параметр servings.
    # Если его нет, передана строка вместо числа или отрицательное число -> fallback на 1 порцию.
    try:
        servings = int(request.GET.get('servings', 1))
        if servings < 1:
            servings = 1
    except ValueError:
        servings = 1

    # Умножаем каждый ингредиент на количество порций
    recipe = {
        ingredient: amount * servings
        for ingredient, amount in DATA[recipe_name].items()
    }

    # Передаем словарь в контекст для рендера в HTML
    context = {
        'recipe': recipe
    }

    return render(request, 'calculator/index.html', context)