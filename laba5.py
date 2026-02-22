import matplotlib.pyplot as plt
from scipy import interpolate
import numpy as np
from scipy.interpolate import make_interp_spline


def plot_theoretical_transmission():
    # ----- Заданные параметры -----
    f = 27.48e9  # частота (Гц)
    d = 2e-3  # толщина (м)
    eps2 = 4.6  # диэлектрическая проницаемость
    eps1 = 1.0  # воздух
    c = 3e8

    # ----- Производные величины -----
    lam = c / f
    n1 = np.sqrt(eps1)
    n2 = np.sqrt(eps2)

    angles_deg = np.linspace(0, 85, 1000)
    angles = np.deg2rad(angles_deg)

    T = []

    for theta in angles:
        # Закон Снелла
        sin_theta2 = n1 * np.sin(theta) / n2
        if abs(sin_theta2) > 1:
            T.append(0)
            continue

        theta2 = np.arcsin(sin_theta2)

        # Коэффициенты Френеля (p-поляризация)
        r12 = (n2 * np.cos(theta) - n1 * np.cos(theta2)) / \
              (n2 * np.cos(theta) + n1 * np.cos(theta2))

        r23 = (n1 * np.cos(theta2) - n2 * np.cos(theta)) / \
              (n1 * np.cos(theta2) + n2 * np.cos(theta))

        t12 = (2 * n1 * np.cos(theta)) / \
              (n2 * np.cos(theta) + n1 * np.cos(theta2))

        t23 = (2 * n2 * np.cos(theta2)) / \
              (n1 * np.cos(theta2) + n2 * np.cos(theta))

        # Фазовый набег
        delta = 2 * np.pi / lam * n2 * d * np.cos(theta2)

        # Полный коэффициент прохождения через пластину
        t_total = (t12 * t23 * np.exp(1j * delta)) / \
                  (1 + r12 * r23 * np.exp(2j * delta))

        T.append(abs(t_total) ** 2)

    T = np.array(T)

    # ----- Построение графика -----
    plt.figure(figsize=(8, 5))
    plt.plot(angles_deg, T)
    plt.axvline(65, linestyle='--')  # угол Брюстера
    plt.xlabel("Угол падения (градусы)")
    plt.ylabel("Коэффициент прохождения T")
    plt.title("Теоретический график прохождения (27.48 ГГц)")
    plt.grid(True)
    plt.ylim(0, 1.1)
    plt.show()


def graphs(name, y_points):
    x_points = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 84]

    sorted_points = sorted(zip(x_points, y_points))
    x_sorted, y_sorted = zip(*sorted_points)

    plt.figure(figsize=(10,6))

    # Отображаем точки
    plt.scatter(x_sorted, y_sorted, color='red', s=100, zorder=5, label='Точки')

    # Соединяем точки линиями
    plt.plot(x_sorted, y_sorted, 'b-', linewidth=2, alpha=0.7, label='Линия')

    # Настройки графика
    label = name
    plt.title(label, fontsize=14, fontweight='bold')
    plt.xlabel('X', fontsize=12)  # Подпись оси X
    plt.ylabel('Y', fontsize=12)  # Подпись оси Y
    plt.grid(True, linestyle='--', alpha=0.7)  # Сетка: пунктирная, полупрозрачная
    plt.legend()  # Отображение легенды

    # Автоматическая настройка осей с небольшим запасом
    x_min, x_max = min(x_sorted), max(x_sorted)
    y_min, y_max = min(y_sorted), max(y_sorted)
    x_range = x_max - x_min
    y_range = y_max - y_min

    plt.xlim(x_min - 0.1 * x_range, x_max + 0.1 * x_range)
    plt.ylim(y_min - 0.1 * y_range, y_max + 0.1 * y_range)

    plt.tight_layout()  # Автоматическая настройка расположения элементов
    plt.show()  # Отображение графика


def graphs_2(name, y1_points, y2_points=None, labels=['График 1', 'График 2']):
    x_points = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 84]

    plt.figure(figsize=(10, 6))

    # Функция для отрисовки одного графика
    def plot_graph(y_points, color, marker, label):
        # Удаляем None значения для корректной сортировки
        valid_data = [(x, y) for x, y in zip(x_points, y_points) if y is not None]
        if valid_data:  # Проверяем, есть ли данные для отрисовки
            x_valid, y_valid = zip(*valid_data)
            sorted_pairs = sorted(zip(x_valid, y_valid))
            x_sorted, y_sorted = zip(*sorted_pairs)

            # Отображаем точки
            plt.scatter(x_sorted, y_sorted, color=color, s=100, zorder=5, marker=marker)
            # Соединяем точки линиями
            plt.plot(x_sorted, y_sorted, color=color, linewidth=2, alpha=0.7, label=label)

            return x_sorted, y_sorted
        return None, None

    # Отрисовываем первый график
    x1, y1 = plot_graph(y1_points, 'blue', 'o', labels[0])

    # Отрисовываем второй график, если он предоставлен
    x2, y2 = None, None
    if y2_points is not None:
        x2, y2 = plot_graph(y2_points, 'red', 's', labels[1])

    # Настройки графика
    plt.title(name, fontsize=14, fontweight='bold')
    plt.xlabel('X', fontsize=12)
    plt.ylabel('Y', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()

    # Автоматическая настройка осей
    all_x = []
    all_y = []

    if x1 and y1:
        all_x.extend(x1)
        all_y.extend(y1)
    if x2 and y2:
        all_x.extend(x2)
        all_y.extend(y2)

    if all_x and all_y:  # Проверяем, есть ли данные
        x_min, x_max = min(all_x), max(all_x)
        y_min, y_max = min(all_y), max(all_y)
        x_range = x_max - x_min
        y_range = y_max - y_min

        plt.xlim(x_min - 0.1 * x_range, x_max + 0.1 * x_range)
        plt.ylim(y_min - 0.1 * y_range, y_max + 0.1 * y_range)

    plt.tight_layout()
    plt.show()

def graphs_3(name, y1_points, y2_points=None, labels=['График 1', 'График 2'], smoothness=100):
    x_points = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 84]

    plt.figure(figsize=(12, 7))

    # Функция для создания плавной кривой
    def create_smooth_curve(x_data, y_data):
        # Удаляем None значения
        valid_data = [(x, y) for x, y in zip(x_data, y_data) if y is not None]
        if not valid_data:
            return None, None

        x_valid, y_valid = zip(*sorted(valid_data))

        # Создаем интерполяцию (кубический сплайн)
        if len(x_valid) >= 4:  # Для кубического сплайна нужно минимум 4 точки
            f = interpolate.interp1d(x_valid, y_valid, kind='cubic',
                                     bounds_error=False, fill_value='extrapolate')
        elif len(x_valid) >= 2:  # Если точек мало, используем линейную интерполяцию
            f = interpolate.interp1d(x_valid, y_valid, kind='linear',
                                     bounds_error=False, fill_value='extrapolate')
        else:
            return x_valid, y_valid

        # Создаем больше точек для плавной линии
        x_smooth = np.linspace(min(x_valid), max(x_valid), smoothness)
        y_smooth = f(x_smooth)

        return x_smooth, y_smooth

    # Функция для отрисовки графика
    def plot_graph(y_points, color, marker, label, line_style='-'):
        # Получаем исходные точки
        valid_data = [(x, y) for x, y in zip(x_points, y_points) if y is not None]
        if valid_data:
            x_valid, y_valid = zip(*sorted(valid_data))

            # Отображаем исходные точки
            plt.scatter(x_valid, y_valid, color=color, s=80, zorder=5,
                        marker=marker, label=f'{label} (точки)')

            # Создаем и отображаем плавную кривую
            x_smooth, y_smooth = create_smooth_curve(x_points, y_points)
            if x_smooth is not None:
                plt.plot(x_smooth, y_smooth, color=color, linewidth=2.5,
                         alpha=0.8, linestyle=line_style, label=f'{label} (плавная)')

    # Отрисовываем графики
    plot_graph(y1_points, '#1f77b4', 'o', labels[0])

    if y2_points is not None:
        plot_graph(y2_points, '#d62728', 's', labels[1], '--')

    # Настройки графика
    plt.title(name, fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('X', fontsize=13)
    plt.ylabel('Y', fontsize=13)
    plt.grid(True, linestyle='--', alpha=0.6, linewidth=0.8)
    plt.legend(fontsize=10, framealpha=0.9)

    # Автоматическая настройка осей
    all_y = [y for y in y1_points if y is not None]
    if y2_points:
        all_y.extend([y for y in y2_points if y is not None])

    if all_y:
        y_min, y_max = min(all_y), max(all_y)
        y_range = y_max - y_min
        plt.ylim(y_min - 0.15 * y_range, y_max + 0.15 * y_range)
        plt.xlim(min(x_points) - 2, max(x_points) + 2)

    plt.tight_layout()
    plt.show()


def plot_theoretical_and_practical():
    # ------------------ Теоретические параметры ------------------
    f = 27.48e9
    d = 2e-3
    eps2 = 4.6
    eps1 = 1.0
    c = 3e8

    lam = c / f
    n1 = np.sqrt(eps1)
    n2 = np.sqrt(eps2)

    angles_deg = np.linspace(0, 85, 1000)
    angles = np.deg2rad(angles_deg)

    T = []

    for theta in angles:
        sin_theta2 = n1 * np.sin(theta) / n2
        if abs(sin_theta2) > 1:
            T.append(0)
            continue

        theta2 = np.arcsin(sin_theta2)

        # p-поляризация
        r12 = (n2*np.cos(theta) - n1*np.cos(theta2)) / \
              (n2*np.cos(theta) + n1*np.cos(theta2))

        r23 = (n1*np.cos(theta2) - n2*np.cos(theta)) / \
              (n1*np.cos(theta2) + n2*np.cos(theta))

        t12 = (2*n1*np.cos(theta)) / \
              (n2*np.cos(theta) + n1*np.cos(theta2))

        t23 = (2*n2*np.cos(theta2)) / \
              (n1*np.cos(theta2) + n2*np.cos(theta))

        delta = 2*np.pi/lam * n2 * d * np.cos(theta2)

        t_total = (t12 * t23 * np.exp(1j*delta)) / \
                  (1 + r12*r23*np.exp(2j*delta))

        T.append(abs(t_total)**2)

    T = np.array(T)

    # ------------------ Практические данные ------------------
    x_points = np.array([0, 5, 10, 15, 20, 25, 30, 35, 40, 45,
                         50, 55, 60, 65, 70, 75, 80, 84])

    y_points_first = np.array([13, 14.5, 13, 11.5, 11.5, 12.5, 14, 14.5,
                               14.5, 15, 16, 17, 18, 21, 21, 21, 20, 18])

    y_points_second = np.array([19.3, 12, 13.2, 13, 12, 15, 15, 15.5,
                                16, 18, 18, 20.1, 20.5, 20.5, 19, 17.5, 9, 5])

    # Нормировка (чтобы сравнивать с теорией 0..1)
    y1_norm = y_points_first / np.max(y_points_first)
    y2_norm = y_points_second / np.max(y_points_second)

    # ------------------ Построение ------------------
    plt.figure(figsize=(9,6))

    plt.plot(angles_deg, T, label="Теория (p-поляризация)")
    plt.scatter(x_points, y1_norm, label="Практика 1")
    plt.scatter(x_points, y2_norm, label="Практика 2")

    plt.axvline(65, linestyle='--', label="Угол Брюстера 65°")

    plt.xlabel("Угол падения (градусы)")
    plt.ylabel("Коэффициент прохождения T")
    plt.title("Теоретический и практические графики")
    plt.grid(True)
    plt.legend()
    plt.ylim(0, 1.1)

    plt.show()


def plot_theoretical_and_practical_smooth():
    # ------------------ Теоретические параметры ------------------
    f = 27.48e9
    d = 2e-3
    eps2 = 4.6
    eps1 = 1.0
    c = 3e8

    lam = c / f
    n1 = np.sqrt(eps1)
    n2 = np.sqrt(eps2)

    angles_deg = np.linspace(0, 85, 1000)
    angles = np.deg2rad(angles_deg)

    T = []

    for theta in angles:
        sin_theta2 = n1 * np.sin(theta) / n2
        if abs(sin_theta2) > 1:
            T.append(0)
            continue

        theta2 = np.arcsin(sin_theta2)

        # p-поляризация
        r12 = (n2*np.cos(theta) - n1*np.cos(theta2)) / \
              (n2*np.cos(theta) + n1*np.cos(theta2))

        r23 = (n1*np.cos(theta2) - n2*np.cos(theta)) / \
              (n1*np.cos(theta2) + n2*np.cos(theta))

        t12 = (2*n1*np.cos(theta)) / \
              (n2*np.cos(theta) + n1*np.cos(theta2))

        t23 = (2*n2*np.cos(theta2)) / \
              (n1*np.cos(theta2) + n2*np.cos(theta))

        delta = 2*np.pi/lam * n2 * d * np.cos(theta2)

        t_total = (t12 * t23 * np.exp(1j*delta)) / \
                  (1 + r12*r23*np.exp(2j*delta))

        T.append(abs(t_total)**2)

    T = np.array(T)

    # ------------------ Практические данные ------------------
    x_points = np.array([0, 5, 10, 15, 20, 25, 30, 35, 40, 45,
                         50, 55, 60, 65, 70, 75, 80, 84])

    y_points_first = np.array([13, 14.5, 13, 11.5, 11.5, 12.5, 14, 14.5,
                               14.5, 15, 16, 17, 18, 21, 21, 21, 20, 18])

    y_points_second = np.array([19.3, 12, 13.2, 13, 12, 15, 15, 15.5,
                                16, 18, 18, 20.1, 20.5, 20.5, 19, 17.5, 9, 5])

    # Нормировка
    y1_norm = y_points_first / np.max(y_points_first)
    y2_norm = y_points_second / np.max(y_points_second)

    # Сглаживание
    x_smooth = np.linspace(x_points.min(), x_points.max(), 300)

    spline1 = make_interp_spline(x_points, y1_norm, k=3)
    spline2 = make_interp_spline(x_points, y2_norm, k=3)

    y1_smooth = spline1(x_smooth)
    y2_smooth = spline2(x_smooth)

    # ------------------ Построение ------------------
    plt.figure(figsize=(9,6))

    plt.plot(angles_deg, T, label="Теория (p-поляризация)")
    plt.plot(x_smooth, y1_smooth, label="Практика 1 (гладкая)")
    plt.plot(x_smooth, y2_smooth, label="Практика 2 (гладкая)")

    plt.scatter(x_points, y1_norm)
    plt.scatter(x_points, y2_norm)

    plt.axvline(65, linestyle='--', label="Угол Брюстера 65°")

    plt.xlabel("Угол падения (градусы)")
    plt.ylabel("Коэффициент прохождения T")
    plt.title("Теоретический и практические графики")
    plt.grid(True)
    plt.legend()
    plt.ylim(0, 1.1)

    plt.show()


if __name__ == '__main__':
    y_points_first = [13, 14.5, 13, 11.5, 11.5, 12.5, 14, 14.5, 14.5, 15, 16, 17, 18, 21, 21, 21, 20, 18]
    y_points_second = [19.3, 12, 13.2, 13, 12, 15, 15, 15.5, 16, 18, 18, 20.1, 20.5, 20.5, 19, 17.5, 9, 5]

    graphs('First chance', y_points_first)
    graphs('Second chance', y_points_second)
    graphs_2('2 графика', y_points_first, y_points_second)
    graphs_3('2 графика (гладкие)', y_points_first, y_points_second)

    plot_theoretical_transmission()
    plot_theoretical_and_practical()
    plot_theoretical_and_practical_smooth()


#поменять полярность для коэф отражения и прохождения