from functools import reduce
import itertools

# До завдання 1 (Окремі функції для map)
def to_square(x): 
    return x * x

def to_double(x): 
    return x * 2

def to_str(x): 
    return str(x)

# До завдання 13 (Кроки конвеєра)
def filter_usd(transactions):
    return [t for t in transactions if t["currency"] == "USD"]

def convert_to_uah(transactions):
    rate = 40
    return [{"id": t["id"], "amount": t["amount"] * rate, "currency": "UAH"} for t in transactions]

def sum_all(transactions):
    return sum(t["amount"] for t in transactions)


if __name__ == "__main__":

    # --- Завдання 1. Перетворення списку (map) ---
    print("--- Завдання 1 ---")
    numbers_1 = [1, 2, 3, 4, 5]
    
    # Варіант через lambda
    res_sq_l = list(map(lambda x: x * x, numbers_1))
    res_db_l = list(map(lambda x: x * 2, numbers_1))
    res_st_l = list(map(lambda x: str(x), numbers_1))
    
    # Варіант через окрему функцію
    res_sq_f = list(map(to_square, numbers_1))
    res_db_f = list(map(to_double, numbers_1))
    res_st_f = list(map(to_str, numbers_1))
    
    print(f"Квадрати (lambda): {res_sq_l}")
    print(f"Подвоєння (функція): {res_db_f}")
    print(f"Рядки (функція): {res_st_f}")


    # --- Завдання 2. Фільтрація (filter) ---
    print("\n--- Завдання 2 ---")
    numbers_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    even_nums = list(filter(lambda x: x % 2 == 0, numbers_2))
    gt_5 = list(filter(lambda x: x > 5, numbers_2))
    mult_3 = list(filter(lambda x: x % 3 == 0, numbers_2))
    
    print(f"Парні: {even_nums}")
    print(f"Більше 5: {gt_5}")
    print(f"Кратні 3: {mult_3}")


    # --- Завдання 3. Агрегація (reduce) ---
    print("\n--- Завдання 3 ---")
    numbers_3 = [1, 2, 3, 4, 5]
    
    sum_res = reduce(lambda acc, x: acc + x, numbers_3)
    prod_res = reduce(lambda acc, x: acc * x, numbers_3)
    max_res = reduce(lambda acc, x: x if x > acc else acc, numbers_3)
    min_res = reduce(lambda acc, x: x if x < acc else acc, numbers_3)
    
    print(f"Сума: {sum_res}, Добуток: {prod_res}")
    print(f"Максимум: {max_res}, Мінімум: {min_res}")


    # --- Завдання 4. Map + Filter ---
    print("\n--- Завдання 4 ---")
    numbers_4 = [1, 2, 3, 4, 5, 6, 7, 8]
    
    map_filter_res = list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers_4)))
    print(f"Квадрати парних: {map_filter_res}")


    # --- Завдання 5. Повний pipeline ---
    print("\n--- Завдання 5 ---")
    numbers_5 = [1, 2, 3, 4, 5, 6]
    
    f_step = filter(lambda x: x > 2, numbers_5)
    m_step = map(lambda x: x * 10, f_step)
    pipeline_res = reduce(lambda acc, x: acc + x, m_step)
    print(f"Сума конвеєра: {pipeline_res}")


    # --- Завдання 6. Обробка користувачів ---
    print("\n--- Завдання 6 ---")
    users = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 35},
        {"name": "Charlie", "age": 30}
    ]
    
    names = list(map(lambda u: u["name"], users))
    older_30 = list(filter(lambda u: u["age"] > 30, users))
    avg_age = sum(map(lambda u: u["age"], users)) / len(users)
    
    print(f"Імена: {names}")
    print(f"Старші 30: {older_30}")
    print(f"Середній вік: {avg_age}")


    # --- Завдання 7. Перетворення структури ---
    print("\n--- Завдання 7 ---")
    single_user = [{"name": "Alice", "age": 25}]
    struct_res = list(map(lambda u: f"{u['name']} ({u['age']})", single_user))
    print(f"Форматована структура: {struct_res}")


    # --- Завдання 8. Обробка замовлень ---
    print("\n--- Завдання 8 ---")
    orders = [
        {"id": 1, "items": [100, 200]},
        {"id": 2, "items": [50, 50, 50]},
    ]
    
    order_sums = list(map(lambda o: sum(o["items"]), orders))
    total_sum = sum(order_sums)
    max_order = max(orders, key=lambda o: sum(o["items"]))
    
    print(f"Суми замовлень: {order_sums}")
    print(f"Загальна сума: {total_sum}")
    print(f"Максимальне замовлення (ID): {max_order['id']}")


    # --- Завдання 9. Flatten список ---
    print("\n--- Завдання 9 ---")
    nested_data = [[1, 2], [3, 4], [5]]
    
    # Варіант через itertools
    flatten_itertools = list(itertools.chain.from_iterable(nested_data))
    # Варіант через reduce
    flatten_reduce = reduce(lambda acc, x: acc + x, nested_data, [])
    
    print(f"Flatten (itertools): {flatten_itertools}")
    print(f"Flatten (reduce): {flatten_reduce}")


    # --- Завдання 10. Обробка тексту ---
    print("\n--- Завдання 10 ---")
    words = ["apple", "banana", "kiwi"]
    
    upper_words = list(map(lambda w: w.upper(), words))
    filtered_words = list(filter(lambda w: len(w) > 4, words))
    total_chars = reduce(lambda acc, w: acc + len(w), words, 0)
    
    print(f"Верхній регістр: {upper_words}")
    print(f"Довжина > 4: {filtered_words}")
    print(f"Загальна кількість символів: {total_chars}")


    # --- Завдання 11. Аналіз продажів ---
    print("\n--- Завдання 11 ---")
    sales = [100, 200, 300, 400]
    
    discounted_sales = list(map(lambda s: s * 0.9, sales))
    avg_check = sum(discounted_sales) / len(discounted_sales)
    max_sale = max(discounted_sales)
    
    print(f"Ціни зі знижкою: {discounted_sales}")
    print(f"Середній чек: {avg_check}, Максимальна покупка: {max_sale}")


    # --- Завдання 12. Обробка даних e-commerce ---
    print("\n--- Завдання 12 ---")
    products = [
        {"name": "A", "price": 100},
        {"name": "B", "price": 200},
        {"name": "C", "price": 300}
    ]
    
    # Обчислення знижки 20%
    discounts = map(lambda p: {"name": p["name"], "price": p["price"] * 0.8}, products)
    # Фільтрація товарів дорожчих за 150
    filtered_prod = filter(lambda p: p["price"] > 150, discounts)
    # Отримання списку назв
    final_names = list(map(lambda p: p["name"], filtered_prod))
    
    print(f"Товари дорожчі за 150 після знижки (назви): {final_names}")


    # --- Завдання 13. Functional Data Processing System ---
    print("\n--- Завдання 13 ---")
    transactions = [
        {"id": 1, "amount": 10, "currency": "USD"},
        {"id": 2, "amount": 50, "currency": "EUR"},
        {"id": 3, "amount": 25, "currency": "USD"}
    ]
    
    def run_pipeline(data, steps):
        current_data = data
        for step in steps:
            current_data = step(current_data)
        return current_data

    pipeline_steps = [filter_usd, convert_to_uah, sum_all]
    total_uah_sum = run_pipeline(transactions, pipeline_steps)
    
    print(f"Загальна сума USD транзакцій у UAH: {total_uah_sum}")
