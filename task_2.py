import numpy as np
import scipy.integrate as spi

def f(x):
    return x ** 2

def monte_carlo_integral(a, b, num_points=1000000):
    # Знаходимо максимальне значення функції на відрізку [a, b] для обмеження прямокутника
    # Оскільки f(x) = x^2 зростає на [0, 2], максимум буде в точці b
    y_max = f(b)
    
    # Генеруємо випадкові координати x та y для точок
    x_random = np.random.uniform(a, b, num_points)
    y_random = np.random.uniform(0, y_max, num_points)
    
    # Рахуємо, скільки точок потрапило під графік функції
    under_curve = np.sum(y_random < f(x_random))
    
    # Площа прямокутника
    rectangle_area = (b - a) * y_max
    
    # Площа під кривою пропорційна кількості точок
    integral_mc = rectangle_area * (under_curve / num_points)
    return integral_mc

if __name__ == "__main__":
    a = 0
    b = 2
    points = 1_000_000
    
    # 1. Обчислення методом Монте-Карло
    mc_result = monte_carlo_integral(a, b, points)
    
    # 2. Обчислення за допомогою SciPy quad (Аналітична перевірка)
    quad_result, error = spi.quad(f, a, b)
    
    # Точне аналітичне значення: Інтеграл x^2 від 0 до 2 дорівнює (2^3)/3 = 8/3 = 2.666667
    exact_value = 8 / 3
    
    print(f"Результат методу Монте-Карло ({points} точок): {mc_result:.6f}")
    print(f"Результат SciPy quad:                        {quad_result:.6f}")
    print(f"Точне математичне значення (8/3):            {exact_value:.6f}")
    print(f"Абсолютна помилка Монте-Карло:               {abs(mc_result - exact_value):.6f}")