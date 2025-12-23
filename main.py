import networkx as nx
import matplotlib.pyplot as plt

# --- ЗАДАНИЕ 1: Создание и визуализация графа ---
print("--- ЗАДАНИЕ 1: Моделирование сети ---")

# Создаем пустой граф
G = nx.Graph()

# Добавляем вершины (районы города/склады)
nodes = ["Склад", "Центр", "Промзона", "Офис", "Клиент Анна", "Клиент Вера", "Почта"]
G.add_nodes_from(nodes)

# Добавляем ребра (дороги) с весами (расстояние в км или время в минутах)
# Структура: (Откуда, Куда, вес)
edges = [
    ("Склад", "Промзона", 5),
    ("Склад", "Центр", 10),
    ("Промзона", "Офис", 4),
    ("Промзона", "Клиент Анна", 12),
    ("Центр", "Офис", 3),
    ("Центр", "Почта", 6),
    ("Офис", "Клиент Вера", 7),
    ("Клиент Анна", "Клиент Вера", 8),
    ("Почта", "Клиент Вера", 4),
    ("Центр", "Клиент Анна", 9) # Доп. связь для интереса
]

# Загружаем ребра в граф. Обрати внимание, я сразу добавляю вес 'weight'
for u, v, w in edges:
    G.add_edge(u, v, weight=w)

# Анализ характеристик
num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()
degrees = dict(G.degree())

print(f"Количество вершин (локаций): {num_nodes}")
print(f"Количество ребер (дорог): {num_edges}")
print("Степень вершин (сколько дорог выходит из каждой точки):")
for node, degree in degrees.items():
    print(f"  - {node}: {degree}")

# Визуализация
plt.figure(figsize=(10, 8))
pos = nx.spring_layout(G, seed=42) # seed фиксирует макет, чтобы не прыгал
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue", font_size=10, font_weight="bold")
# Рисуем веса ребер на графике
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Логистическая сеть доставки")
plt.show() # Откроет картинку


# --- ЗАДАНИЕ 2: Реализация DFS и BFS ---
print("\n--- ЗАДАНИЕ 2: Поиск путей (DFS и BFS) ---")

# Напишем функции поиска сами, чтобы понять логику (и для зачета)
# Мы ищем путь от "Склад" до "Клиент Вера"

def dfs_paths(graph, start, goal):
    """Поиск в глубину (идет до упора по одной ветке)"""
    stack = [(start, [start])] # Стек хранит (текущая_вершина, путь_к_ней)
    while stack:
        (vertex, path) = stack.pop() # Берем последний добавленный (LIFO)
        # Получаем соседей, которых нет в пути (чтобы не ходить кругами)
        for next_node in set(graph.neighbors(vertex)) - set(path):
            if next_node == goal:
                yield path + [next_node]
            else:
                stack.append((next_node, path + [next_node]))

def bfs_paths(graph, start, goal):
    """Поиск в ширину (проверяет всех соседей, потом соседей соседей)"""
    queue = [(start, [start])] # Очередь (FIFO)
    while queue:
        (vertex, path) = queue.pop(0) # Берем ПЕРВЫЙ добавленный
        for next_node in set(graph.neighbors(vertex)) - set(path):
            if next_node == goal:
                yield path + [next_node]
            else:
                queue.append((next_node, path + [next_node]))

start_node = "Склад"
end_node = "Клиент Вера"

# Получаем первые найденные пути (генераторы могут выдать много, берем по одному для примера)
dfs_result = list(dfs_paths(G, start_node, end_node))
bfs_result = list(bfs_paths(G, start_node, end_node))

print(f"Пути из '{start_node}' в '{end_node}':")
print(f"DFS (в глубину): {dfs_result[0]}") 
print(f"BFS (в ширину): {bfs_result[0]}")

# --- ЗАДАНИЕ 3: Алгоритм Дейкстры ---
print("\n--- ЗАДАНИЕ 3: Кратчайший путь (Дейкстра) ---")

# Используем встроенную функцию networkx, так как писать Дейкстру с нуля 
# обычно просят на более продвинутых этапах, а тут важно уметь применять.
# Но если нужно - скажи, напишем вручную!

shortest_path = nx.dijkstra_path(G, source="Склад", target="Клиент Вера", weight='weight')
shortest_path_length = nx.dijkstra_path_length(G, source="Склад", target="Клиент Вера", weight='weight')

print(f"Самый быстрый маршрут (учитывая веса): {shortest_path}")
print(f"Длина маршрута (время/км): {shortest_path_length}")

# Таблица кратчайших путей от Склада ко всем
print("\nКратчайшие пути от Склада ко всем точкам:")
all_paths = nx.single_source_dijkstra_path(G, source="Склад", weight='weight')
for target, path in all_paths.items():
    print(f"  -> {target}: {path}")