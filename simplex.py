# simplex.py
# Реализация симплекс-метода для задачи:
# Z = 5x1 + 4x2 -> max
# x1 + x2 <= 5
# 2x1 + x2 <= 8
# x1 + 2x2 <= 8
# x1, x2 >= 0

class SimplexSolver:
    def __init__(self, c, A, b):
        """
        c: коэффициенты целевой функции (максимизация)
        A: матрица ограничений (левая часть)
        b: правые части ограничений
        """
        self.c = c
        self.A = A
        self.b = b
        self.num_vars = len(c)
        self.num_constraints = len(b)
        self.tableau = self._build_tableau()

    def _build_tableau(self):
        """Построение начальной симплекс-таблицы"""
        # Строк: ограничения + 1 строка для Z
        # Колонок: переменные + слэк-переменные + правая часть
        tableau = []
        # Добавляем ограничения со слэк-переменными
        for i in range(self.num_constraints):
            row = self.A[i][:] + [0] * self.num_constraints
            row[self.num_vars + i] = 1  # слэк-переменная
            row.append(self.b[i])
            tableau.append(row)
        # Добавляем строку целевой функции (с обратным знаком для максимизации)
        z_row = [-x for x in self.c] + [0] * self.num_constraints + [0]
        tableau.append(z_row)
        return tableau

    def _get_pivot_col(self):
        """Выбор входящей переменной (наиболее отрицательный коэффициент в Z-строке)"""
        last_row = self.tableau[-1][:-1]
        min_val = min(last_row)
        if min_val >= 0:
            return -1  # оптимум достигнут
        return last_row.index(min_val)

    def _get_pivot_row(self, pivot_col):
        """Выбор выходящей переменной (минимальное отношение b / a_ij)"""
        min_ratio = float('inf')
        pivot_row = -1
        for i in range(self.num_constraints):
            if self.tableau[i][pivot_col] > 0:
                ratio = self.tableau[i][-1] / self.tableau[i][pivot_col]
                if ratio < min_ratio:
                    min_ratio = ratio
                    pivot_row = i
        return pivot_row

    def _pivot(self, pivot_row, pivot_col):
        """Пересчёт таблицы вокруг опорного элемента"""
        pivot_val = self.tableau[pivot_row][pivot_col]
        # Делим строку на pivot_val
        self.tableau[pivot_row] = [x / pivot_val for x in self.tableau[pivot_row]]
        # Обнуляем остальные строки в столбце pivot_col
        for i in range(len(self.tableau)):
            if i != pivot_row:
                factor = self.tableau[i][pivot_col]
                self.tableau[i] = [self.tableau[i][j] - factor * self.tableau[pivot_row][j] 
                                   for j in range(len(self.tableau[i]))]

    def solve(self):
        """Решение задачи симплекс-методом"""
        iteration = 0
        while True:
            pivot_col = self._get_pivot_col()
            if pivot_col == -1:
                break
            pivot_row = self._get_pivot_row(pivot_col)
            if pivot_row == -1:
                return {"error": "Задача не ограничена"}
            self._pivot(pivot_row, pivot_col)
            iteration += 1
            print(f"Итерация {iteration}: pivot ({pivot_row}, {pivot_col})")
        
        # Извлекаем решение
        solution = [0] * self.num_vars
        for j in range(self.num_vars):
            # Ищем столбец, где есть 1 и остальные 0
            col = [self.tableau[i][j] for i in range(self.num_constraints)]
            if col.count(1) == 1 and col.count(0) == self.num_constraints - 1:
                row = col.index(1)
                solution[j] = self.tableau[row][-1]
            else:
                solution[j] = 0
        
        max_value = self.tableau[-1][-1]
        return {"solution": solution, "max_value": max_value, "iterations": iteration}


# ----------------------
# Функции по заданию
def calculate_objective(x1, x2):
    """Вычисление целевой функции Z = 5x1 + 4x2"""
    return 5 * x1 + 4 * x2

def print_constraints():
    """Вывод ограничений задачи"""
    print("Ограничения:")
    print("1) x1 + x2 <= 5")
    print("2) 2x1 + x2 <= 8")
    print("3) x1 + 2x2 <= 8")
    print("x1 >= 0, x2 >= 0")


# ----------------------
# Основная программа (запуск при выполнении файла)
if __name__ == "__main__":
    print("=" * 50)
    print("РЕШЕНИЕ СИМПЛЕКС-МЕТОДОМ")
    print("=" * 50)
    print("Целевая функция: Z = 5*x1 + 4*x2 -> max")
    print_constraints()
    print()

    # Данные задачи
    c = [5, 4]                 # коэффициенты Z
    A = [[1, 1], [2, 1], [1, 2]]  # левая часть ограничений
    b = [5, 8, 8]             # правые части

    solver = SimplexSolver(c, A, b)
    result = solver.solve()

    if "error" in result:
        print("Ошибка:", result["error"])
    else:
        print("\nРЕЗУЛЬТАТ:")
        print(f"Оптимальное решение: x1 = {result['solution'][0]:.2f}, x2 = {result['solution'][1]:.2f}")
        print(f"Максимальное значение Z = {result['max_value']:.2f}")
        
        # Проверка через отдельную функцию
        check = calculate_objective(result['solution'][0], result['solution'][1])
        print(f"Проверка через calculate_objective: Z = {check:.2f}")
        
        print(f"\nКоличество итераций: {result['iterations']}")