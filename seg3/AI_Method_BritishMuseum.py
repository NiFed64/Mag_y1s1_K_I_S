import time
import matplotlib.pyplot as plt
import numpy as np
from itertools import product
from collections import defaultdict
import os

# ======================
# ЧИСТЫЕ ФУНКЦИИ РАСЧЕТА (без вывода и визуализации)
# ======================

def count_lucky_tickets_basic():
    """Базовый полный перебор без детального вывода"""
    count = 0
    for ticket in product(range(10), repeat=6):
        if sum(ticket[:3]) == sum(ticket[3:]):
            count += 1
    return count

def optimized_count_lucky_tickets_fast():
    """Оптимизированный расчет без детального вывода"""
    sums = {}
    for combo in product(range(10), repeat=3):
        s = sum(combo)
        sums[s] = sums.get(s, 0) + 1
    
    return sum(count * count for count in sums.values())

# ======================
# ФУНКЦИИ АНАЛИЗА И ВИЗУАЛИЗАЦИИ
# ======================

def analyze_full_search():
    """Детальный анализ полного перебора"""
    print("\n" + "="*60)
    print("РАБОТА АЛГОРИТМА ПОЛНОГО ПЕРЕБОРА (БРИТАНСКИЙ МУЗЕЙ)")
    print("="*60)
    
    total_checked = 0
    lucky_found = 0
    lucky_examples = []
    
    start_time = time.perf_counter()
    
    # Анализ распределения сумм
    sum_distribution = defaultdict(int)
    for combo in product(range(10), repeat=3):
        s = sum(combo)
        sum_distribution[s] += 1
    
    # Визуализация распределения сумм
    plt.figure(figsize=(10, 5))
    plt.bar(sum_distribution.keys(), sum_distribution.values(), color='skyblue')
    plt.title('Распределение сумм для трех цифр (0-9)')
    plt.xlabel('Сумма цифр')
    plt.ylabel('Количество комбинаций')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('sum_distribution.png')
    
    # Подсчет счастливых билетов
    for ticket in product(range(10), repeat=6):
        total_checked += 1
        if sum(ticket[:3]) == sum(ticket[3:]):
            lucky_found += 1
            if len(lucky_examples) < 5:
                lucky_examples.append(ticket)
    
    execution_time = time.perf_counter() - start_time
    
    # Вывод результатов
    print(f"\n РЕЗУЛЬТАТЫ ПОЛНОГО ПЕРЕБОРА:")
    print(f"   • Общее количество проверенных комбинаций: {total_checked:,}")
    print(f"   • Найдено счастливых билетов: {lucky_found:,}")
    print(f"   • Процент счастливых билетов: {(lucky_found/total_checked)*100:.2f}%")
    print(f"   • Время выполнения: {execution_time:.4f} секунд")
    
    print("\n ПРИМЕРЫ СЧАСТЛИВЫХ БИЛЕТОВ:")
    for i, ticket in enumerate(lucky_examples, 1):
        ticket_str = ''.join(map(str, ticket))
        print(f"   {i}. {ticket_str[:3]} | {ticket_str[3:]} (сумма: {sum(ticket[:3])})")
    
    # Визуализация доли счастливых билетов
    plt.figure(figsize=(8, 8))
    plt.pie([lucky_found, total_checked - lucky_found], 
            labels=['Счастливые', 'Обычные'],
            autopct='%1.1f%%',
            colors=['#ff9999', '#66b3ff'],
            explode=(0.05, 0))
    plt.title('Доля счастливых билетов')
    plt.savefig('lucky_ratio.png')
    
    return lucky_found, execution_time

def analyze_optimized_method():
    """Детальный анализ оптимизированного метода"""
    print("\n" + "="*60)
    print("РАБОТА ОПТИМИЗИРОВАННОГО АЛГОРИТМА")
    print("="*60)
    
    start_time = time.perf_counter()
    
    # Шаг 1: Предвычисление сумм
    sums = {}
    operations = 0
    
    for combo in product(range(10), repeat=3):
        operations += 1
        s = sum(combo)
        sums[s] = sums.get(s, 0) + 1
    
    # Шаг 2: Расчет через математическое свойство
    count = 0
    calculation_details = []
    
    for s in sorted(sums.keys()):
        operations += 1
        combinations = sums[s]
        contribution = combinations ** 2
        count += contribution
        if len(calculation_details) < 10:
            calculation_details.append((s, combinations, contribution))
    
    execution_time = time.perf_counter() - start_time
    
    # Вывод результатов
    print(f"\n ДЕТАЛИ РАСЧЕТОВ:")
    print("┌───────┬───────────────┬──────────────────┐")
    print("│ Сумма │ Комбинаций    │ Вклад (квадрат)  │")
    print("├───────┼───────────────┼──────────────────┤")
    for s, comb, contrib in calculation_details:
        print(f"│ {s:3d}   │ {comb:12,d}  │ {contrib:15,d}  │")
    print("└───────┴───────────────┴──────────────────┘")
    print("... (расчеты для остальных сумм аналогичны)")
    
    print(f"\n ИТОГОВЫЙ РЕЗУЛЬТАТ: {count:,} счастливых билетов")
    print(f" Время выполнения: {execution_time:.8f} секунд")
    print(f" Общее количество операций: {operations:,}")
    
    # Визуализация эффективности
    plt.figure(figsize=(10, 6))
    methods = ['Полный перебор', 'Оптимизированный']
    ops = [10**6, operations]  # 1,000,000 vs фактическое количество
    
    bars = plt.bar(methods, ops, color=['#ff6666', '#66ff66'])
    plt.yscale('log')
    plt.title('Сравнение количества операций')
    plt.ylabel('Количество операций (логарифмическая шкала)')
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height):,}',
                ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('operations_comparison.png')
    
    return count, execution_time, operations

def benchmark_optimized_algorithm(iterations=1000):
    """Точное измерение производительности оптимизированного алгоритма"""
    print(f"\n БЕНЧМАРК: {iterations} итераций для точного замера времени...")
    
    total_time = 0
    progress_points = {i: False for i in [10, 25, 50, 75, 100]}
    
    for i in range(1, iterations + 1):
        start = time.perf_counter()
        _ = optimized_count_lucky_tickets_fast()
        end = time.perf_counter()
        total_time += (end - start)
        
        # Показываем прогресс только в ключевые моменты
        progress = i * 100 // iterations
        for point in sorted(progress_points.keys()):
            if progress >= point and not progress_points[point]:
                print(f"   Выполнено: {point}% ({i}/{iterations} итераций)")
                progress_points[point] = True
    
    avg_time = total_time / iterations
    print(f" Среднее время выполнения: {avg_time:.9f} секунд")
    return avg_time

# ======================
# ОСНОВНАЯ ФУНКЦИЯ АНАЛИЗА
# ======================

def main_analysis():
    """Основная функция с последовательным анализом"""
    print("="*70)
    print("АЛГОРИТМ 'БРИТАНСКОГО МУЗЕЯ': АНАЛИЗ СЧАСТЛИВЫХ БИЛЕТОВ")
    print("="*70)
    
    # Создаем директорию для графиков
    if not os.path.exists('results'):
        os.makedirs('results')
    
    # 1. Анализ полного перебора
    count_base, time_base = analyze_full_search()
    
    # 2. Анализ оптимизированного метода
    count_opt, time_opt, ops_opt = analyze_optimized_method()
    
    # 3. Точный бенчмарк оптимизированного метода
    avg_time_opt = benchmark_optimized_algorithm(iterations=500)
    
    # 4. Сравнение результатов
    print("\n" + "="*60)
    print("ИТОГОВОЕ СРАВНЕНИЕ")
    print("="*60)
    
    print(f"\n КОРРЕКТНОСТЬ РЕЗУЛЬТАТОВ:")
    print(f"   • Полный перебор: {count_base:,} билетов")
    print(f"   • Оптимизированный метод: {count_opt:,} билетов")
    print(f"   • {'Результаты совпадают' if count_base == count_opt else 'Расхождение'}")
    
    print(f"\n ПРОИЗВОДИТЕЛЬНОСТЬ:")
    print(f"   • Полный перебор: {time_base:.4f} секунд")
    print(f"   • Оптимизированный (один запуск): {time_opt:.8f} секунд")
    print(f"   • Оптимизированный (усредненное): {avg_time_opt:.9f} секунд")
    
    # Расчет ускорения
    acceleration = time_base / avg_time_opt
    
    print(f"\n УСКОРЕНИЕ:")
    if acceleration > 1000:
        print(f"  • Абсолютное ускорение: в {acceleration/1000:.1f} тысяч раз")
    elif acceleration > 1000000:
        print(f"  • Абсолютное ускорение: в {acceleration/1000000:.1f} миллионов раз")
    else:
        print(f"  • Абсолютное ускорение: в {acceleration:.0f} раз")
    
    print(f"\n ЭФФЕКТИВНОСТЬ АЛГОРИТМА:")
    theoretical_reduction = 10**6 / (2 * 10**3)  # 1,000,000 / 2,000 = 500
    practical_reduction = 10**6 / ops_opt
    
    print(f"  • Теоретическое сокращение операций: в {theoretical_reduction:.0f} раз")
    print(f"  • Фактическое сокращение операций: в {practical_reduction:.0f} раз")
    print(f"  • Эффективность оптимизации: {practical_reduction/theoretical_reduction*100:.1f}%")
    
    # Финальная визуализация
    plt.figure(figsize=(10, 6))
    methods = ['Полный\nперебор', 'Оптимизированный\nметод']
    times = [time_base, avg_time_opt]
    
    bars = plt.bar(methods, times, color=['#ff6666', '#66ff66'])
    plt.yscale('log')
    plt.title('Сравнение времени выполнения')
    plt.ylabel('Время (секунды, логарифмическая шкала)')
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.6f}',
                ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('results/time_comparison.png')
    
    print(f"\n ВСЕ ГРАФИКИ СОХРАНЕНЫ В ПАПКЕ 'results':")
    print("   • results/sum_distribution.png")
    print("   • results/lucky_ratio.png") 
    print("   • results/operations_comparison.png")
    print("   • results/time_comparison.png")
    
    print("\n" + "="*70)
    print("АНАЛИЗ ЗАВЕРШЕН. КЛЮЧЕВОЙ ВЫВОД:")
    print("="*70)
    print("Знание математических свойств задачи позволяет радикально")
    print(f"ускорить решение: с {time_base:.4f}с до {avg_time_opt:.9f}с")
    print(f"(ускорение более чем в {acceleration:,.0f} раз!)")
    print("\nЭто демонстрирует суть интеллектуальных методов:")
    print("анализ предметной области важнее вычислительной мощности!")

# ======================
# ТОЧКА ВХОДА
# ======================

if __name__ == "__main__":
    main_analysis()
