import time

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount %= coin
            
    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    
    # Таблиця для збереження мінімальної кількості монет для кожної суми від 0 до amount
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    
    # Таблиця для відстеження, яка саме монета була використана остання
    coin_used = [-1] * (amount + 1)
    
    for s in range(1, amount + 1):
        for coin in coins:
            if s >= coin and min_coins[s - coin] + 1 < min_coins[s]:
                min_coins[s] = min_coins[s - coin] + 1
                coin_used[s] = coin
                
    # Якщо суму неможливо зібрати (для нашого набору з '1' це неможливо, але для безпеки коду)
    if min_coins[amount] == float('inf'):
        return {}
        
    # Відновлюємо словник монет
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
        
    return result

# Швидкий тест та замір часу
if __name__ == "__main__":
    test_amount = 113
    print(f"Жадібний для {test_amount}:", find_coins_greedy(test_amount))
    print(f"Динаміка для {test_amount}:", find_min_coins(test_amount))
    
    # Тест на великій сумі
    large_amount = 55432
    
    start = time.time()
    find_coins_greedy(large_amount)
    t_greedy = time.time() - start
    
    start = time.time()
    find_min_coins(large_amount)
    t_dynamic = time.time() - start
    
    print(f"\nЧас виконання для суми {large_amount}:")
    print(f"Жадібний алгоритм: {t_greedy:.6f} сек")
    print(f"Динамічне програмування: {t_dynamic:.6f} сек")