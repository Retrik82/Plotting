import matplotlib.pyplot as plt

def graphs(name, y_points):
    x_points = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

    sorted_points = sorted(zip(x_points, y_points))
    x_sorted, y_sorted = zip(*sorted_points)

    plt.figure(figsize=(10,6))

    # Отображаем точки
    plt.scatter(x_sorted, y_sorted, color='red', s=100, zorder=5, label='Точки')

    # Соединяем точки линиями
    plt.plot(x_sorted, y_sorted, 'b-', linewidth=2, alpha=0.7, label='Линия')

    # Настройки графика
    label = f'График по частоте f = {name}'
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


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    y_points_29 = [0.01, 0.01, 0.02, 0.05, 0.12, 0.166, 0.2, 0.23, 0.33, 0.37,
                   0.33, 0.23, 0.2, 0.166, 0.12, 0.05, 0.02, 0.01, 0.01]
    y_points_27 = [0.01, 0.036, 0.04, 0.05, 0.1, 0.12, 0.22, 0.30, 0.44, 0.5,
                   0.44, 0.30, 0.22, 0.12, 0.1, 0.05, 0.04, 0.036, 0.01]
    y_points_26 = [0.0277, 0.0277, 0.077, 0.08, 0.16, 0.33, 0.456, 0.555, 0.784, 0.8,
                   0.784, 0.555, 0.456, 0.33, 0.16, 0.08, 0.077, 0.0277, 0.0277]

    graphs('2.9', y_points_29)
    graphs('2.7', y_points_27)
    graphs('2.6', y_points_26)

