import matplotlib.pyplot as plt
import math
import random
import time
import numpy as np

# Вспомогательная функция: косое произведение векторов
def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

# Алгоритм Джарвиса
def jarvis_march(points):
    if len(points) <= 1:
        return points[:]
    
    # Находим самую левую нижнюю точку
    leftmost = min(points, key=lambda p: (p[0], p[1]))
    hull = [leftmost]
    current = leftmost
    
    while True:
        next_point = points[0] if points[0] != current else points[1]
        
        for candidate in points:
            if candidate == current:
                continue
            cr = cross(current, next_point, candidate)
            if cr < 0 or (cr == 0 and 
               ((candidate[0]-current[0])**2 + (candidate[1]-current[1])**2) > 
               ((next_point[0]-current[0])**2 + (next_point[1]-current[1])**2)):
                next_point = candidate
        
        if next_point == leftmost:
            break
            
        hull.append(next_point)
        current = next_point
    
    return hull

# Алгоритм Грэхема
def graham_scan(points):
    if len(points) <= 1:
        return points[:]
    
    pivot = min(points, key=lambda p: (p[1], p[0]))
    
    def polar_key(p):
        dx, dy = p[0] - pivot[0], p[1] - pivot[1]
        return (math.atan2(dy, dx), dx*dx + dy*dy)
    
    sorted_points = sorted(points, key=polar_key)
    
    # Удаляем дубликаты
    unique = []
    for p in sorted_points:
        if not unique or (abs(p[0] - unique[-1][0]) > 1e-9 or abs(p[1] - unique[-1][1]) > 1e-9):
            unique.append(p)
    
    hull = []
    for p in unique:
        while len(hull) >= 2 and cross(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    
    return hull

# Генерация точек с динамическим seed
def generate_points(n, seed=None, distribution='uniform'):
    """
    Генерация точек с возможностью выбора распределения
    :param n: количество точек
    :param seed: если None - генерация на основе времени
    :param distribution: 'uniform', 'normal', 'clustered'
    """
    if seed is None:
        seed = int(time.time() * 1000) % (2**32 - 1)
    random.seed(seed)
    np.random.seed(seed)
    
    if distribution == 'uniform':
        return [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]
    
    elif distribution == 'normal':
        x = np.random.normal(50, 15, n)
        y = np.random.normal(50, 15, n)
        return list(zip(x.tolist(), y.tolist()))
    
    elif distribution == 'clustered':
        centers = [(20, 20), (80, 20), (50, 80)]
        points = []
        for _ in range(n):
            center = random.choice(centers)
            points.append((
                random.gauss(center[0], 5),
                random.gauss(center[1], 5)
            ))
        return points

# Интерактивный режим тестирования
def run_comparison():
    while True:
        print("\n" + "="*50)
        print("Настройки генерации точек:")
        n = int(input("Количество точек (рекомендуется 100-5000): ") or "1000")
        dist = input("Распределение (uniform/normal/clustered) [uniform]: ") or "uniform"
        seed_input = input("Seed (Enter для случайного): ")
        
        seed = int(seed_input) if seed_input.strip() else None
        
        print(f"\nГенерация {n} точек с распределением '{dist}' и seed={seed if seed is not None else 'динамическим'}...")
        points = generate_points(n, seed, dist)
        
        # Тестирование алгоритмов
        start = time.time()
        jarvis_hull = jarvis_march(points)
        jarvis_time = time.time() - start
        
        start = time.time()
        graham_hull = graham_scan(points)
        graham_time = time.time() - start
        
        print(f"\nРезультаты:")
        print(f"Точек на оболочке: {len(graham_hull)}")
        print(f"Время Джарвиса: {jarvis_time:.6f} сек")
        print(f"Время Грэхема: {graham_time:.6f} сек")
        print(f"Ускорение Грэхема: {jarvis_time/graham_time:.1f}x")
        
        # Визуализация
        plt.figure(figsize=(14, 7))
        
        # Джарвис
        plt.subplot(1, 2, 1)
        plt.scatter(*zip(*points), s=3, alpha=0.5, color='steelblue')
        j_hull = jarvis_hull + [jarvis_hull[0]]
        plt.plot(*zip(*j_hull), 'r-', linewidth=2, label=f'Джарвис (n={len(jarvis_hull)})')
        plt.title(f'Джарвис: {jarvis_time:.4f} сек')
        plt.legend()
        plt.grid(True)
        
        # Грэхем
        plt.subplot(1, 2, 2)
        plt.scatter(*zip(*points), s=3, alpha=0.5, color='steelblue')
        g_hull = graham_hull + [graham_hull[0]]
        plt.plot(*zip(*g_hull), 'g-', linewidth=2, label=f'Грэхем (n={len(graham_hull)})')
        plt.title(f'Грэхем: {graham_time:.4f} сек')
        plt.legend()
        plt.grid(True)
        
        plt.suptitle(f'Сравнение для {n} точек ({dist} распределение)', fontsize=14)
        plt.tight_layout(rect=[0, 0, 1, 0.95])
        
        # Сохранение с уникальным именем
        timestamp = int(time.time())
        plt.savefig(f'hull_comparison_{timestamp}.png', dpi=120)
        print(f"График сохранён как hull_comparison_{timestamp}.png")
        
        plt.show()
        
        if input("\nПовторить тест? (y/n): ").lower() != 'y':
            break

if __name__ == "__main__":
    print("Добро пожаловать в интерактивный тест выпуклых оболочек!")
    print("Для выхода введите 'n' при запросе повторного теста.\n")
    run_comparison()
