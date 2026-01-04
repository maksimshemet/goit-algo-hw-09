import timeit
from typing import Dict, List


# Доступні номінали монет (відсортовані за спаданням для жадібного алгоритму)
COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> Dict[int, int]:
    """
    Жадібний алгоритм для знаходження мінімальної кількості монет.
    
    Алгоритм вибирає найбільші доступні монети, поки сума не буде сформована.
    Працює оптимально для стандартних систем монет, але не завжди дає
    оптимальний результат для довільних наборів монет.
    
    Args:
        amount: Сума для розміну
        
    Returns:
        Словник з номіналами монет та їх кількістю
        
    Example:
        >>> find_coins_greedy(113)
        {50: 2, 10: 1, 2: 1, 1: 1}
    """
    if amount <= 0:
        return {}
    
    result = {}
    remaining = amount
    
    for coin in COINS:
        if remaining >= coin:
            count = remaining // coin
            result[coin] = count
            remaining = remaining % coin
            if remaining == 0:
                break
    
    return result


def find_min_coins(amount: int) -> Dict[int, int]:
    """
    Динамічне програмування для знаходження мінімальної кількості монет.
    
    Алгоритм гарантує оптимальне рішення для будь-якого набору монет,
    але має більшу складність за часом та пам'яттю.
    
    Args:
        amount: Сума для розміну
        
    Returns:
        Словник з номіналами монет та їх кількістю, або порожній словник,
        якщо суму неможливо сформувати
        
    Example:
        >>> find_min_coins(113)
        {50: 2, 10: 1, 2: 1, 1: 1}
    """
    if amount <= 0:
        return {}
    
    # dp[i] - мінімальна кількість монет для суми i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # Таблиця для зберігання останньої використаної монети
    coin_used = [-1] * (amount + 1)
    
    # Заповнення таблиці динамічного програмування
    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin
    
    # Перевірка, чи можна сформувати суму
    if dp[amount] == float('inf'):
        return {}
    
    # Відновлення використаних монет
    result = {}
    i = amount
    while i > 0:
        coin = coin_used[i]
        result[coin] = result.get(coin, 0) + 1
        i -= coin
    
    return result


def count_coins(coins_dict: Dict[int, int]) -> int:
    """
    Підраховує загальну кількість монет у словнику.
    
    Args:
        coins_dict: Словник з номіналами та кількістю монет
        
    Returns:
        Загальна кількість монет
    """
    return sum(coins_dict.values())


def compare_algorithms(amounts: List[int], iterations: int = 1000) -> None:
    """
    Порівнює продуктивність жадібного алгоритму та динамічного програмування.
    
    Args:
        amounts: Список сум для тестування
        iterations: Кількість ітерацій для кожного тесту
    """
    results = []
    
    print("\n" + "=" * 70)
    print("Порівняння продуктивності алгоритмів")
    print("=" * 70)
    print(f"{'Сума':>8} | {'Жадібний (с)':>15} | {'ДП (с)':>12} | {'Прискорення':>12}")
    print("-" * 70)
    
    for amount in amounts:
        time_greedy = timeit.timeit(
            lambda: find_coins_greedy(amount), 
            number=iterations
        )
        time_dp = timeit.timeit(
            lambda: find_min_coins(amount), 
            number=iterations
        )
        
        speedup = time_dp / time_greedy if time_greedy > 0 else 0
        results.append((amount, time_greedy, time_dp, speedup))
        
        print(
            f"{amount:>8} | {time_greedy:>15.8f} | {time_dp:>12.8f} | "
            f"{speedup:>11.2f}x"
        )
    
    print("=" * 70)
    
    # Статистика
    avg_speedup = sum(r[3] for r in results) / len(results)
    print(f"\nСереднє прискорення жадібного алгоритму: {avg_speedup:.2f}x")
    
    return results


def verify_results(amounts: List[int]) -> None:
    """
    Перевіряє, що обидва алгоритми дають однакову кількість монет.
    
    Args:
        amounts: Список сум для перевірки
    """
    print("\n" + "=" * 70)
    print("Перевірка коректності результатів")
    print("=" * 70)
    print(f"{'Сума':>8} | {'Жадібний':>20} | {'ДП':>20} | {'Збігаються':>12}")
    print("-" * 70)
    
    all_match = True
    for amount in amounts:
        greedy_result = find_coins_greedy(amount)
        dp_result = find_min_coins(amount)
        
        greedy_count = count_coins(greedy_result)
        dp_count = count_coins(dp_result)
        
        match = "✓" if greedy_count == dp_count else "✗"
        if greedy_count != dp_count:
            all_match = False
        
        print(
            f"{amount:>8} | {greedy_count:>20} | {dp_count:>20} | {match:>12}"
        )
    
    print("=" * 70)
    if all_match:
        print("\n✓ Всі результати збігаються!")
    else:
        print("\n✗ Знайдено розбіжності в результатах!")


def main():
    """Головна функція для демонстрації роботи алгоритмів."""
    # Тестовий приклад
    test_amount = 113
    print("Тестовий приклад для суми 113:")
    print(f"Жадібний алгоритм: {find_coins_greedy(test_amount)}")
    print(f"Динамічне програмування: {find_min_coins(test_amount)}")
    
    # Перевірка коректності
    test_amounts = [15, 60, 113, 129, 130, 200, 500, 999, 1005]
    verify_results(test_amounts)
    
    # Порівняння продуктивності
    compare_algorithms(test_amounts, iterations=1000)


if __name__ == "__main__":
    main()

