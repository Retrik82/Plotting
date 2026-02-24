import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

# Ваши данные
x = np.array([0, 2, 5, 6, 8, 10, 12, 14, 17, 15, 22, 20, 25, 23, 31, 29, 34, 32, 46, 51, 55])
y = np.array([0.42, 1.1, 0.18, 0.14, 0.75, 1.1, 0.58, 0.3, 0.1, 0.5, 0.27, 0.42, 0.62, 0.36, 0.24, 0.24, 0.36, 0.28, 0.12, 0.06, 0.02])

# 1. Нормализация y по максимуму
y_normalized = y / np.max(y)

# 2. Фильтрация данных для первой четверти (0-90 градусов)
mask = (x >= 0) & (x <= 90)
x_filtered = x[mask]
y_filtered = y_normalized[mask]

# 3. Преобразование x из градусов в радианы
x_rad = np.deg2rad(x_filtered)

# 4. Сортировка данных по углу
sorted_indices = np.argsort(x_rad)
x_sorted = x_rad[sorted_indices]
y_sorted = y_filtered[sorted_indices]

# 5. Создание сглаженной кривой
x_smooth = np.linspace(x_sorted.min(), x_sorted.max(), 300)
spl = make_interp_spline(x_sorted, y_sorted, k=3)
y_smooth = spl(x_smooth)

# 6. Построение графика
plt.figure(figsize=(10, 8))
ax = plt.subplot(111, projection='polar')

# Построение сглаженной линии и точек
ax.plot(x_smooth, y_smooth, 'b-', linewidth=2, label='Сглаженная кривая')
ax.plot(x_sorted, y_sorted, 'ro', markersize=6, label='Исходные точки')

# 7. Настройка внешнего вида - 0° справа (восток), 90° вверх (север)
ax.set_theta_zero_location('E')  # 0° справа (восток)
ax.set_theta_direction(-1)        # Угол увеличивается против часовой стрелки

# Ограничиваем отображение только первой четвертью (0-90 градусов)
ax.set_thetamin(0)
ax.set_thetamax(90)

# Настройка делений радиуса
ax.set_rticks([0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_rlabel_position(45)
ax.grid(True)

# Добавление подписей углов
ax.set_xticks(np.deg2rad([0, 30, 60, 90]))
ax.set_xticklabels(['0°', '30°', '60°', '90°'])

# Добавление подписей направлений
ax.text(np.deg2rad(0), ax.get_rmax()*1.1, '0° (Восток)', ha='center', va='center')
ax.text(np.deg2rad(90), ax.get_rmax()*1.1, '90° (Север)', ha='center', va='center')

# Добавление легенды и заголовка
plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
plt.title('Полярный график (первая четверть, 0-90°)\n0° - справа (восток), 90° - вверх (север)\ny нормализован по максимуму, линия сглажена', 
          pad=20)

plt.tight_layout()
plt.show()