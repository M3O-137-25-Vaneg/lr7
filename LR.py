class Node:
    def __init__(self, name, children=None):
        self.name = name
        self.children = children or []

    def add_child(self, child_node):
        self.children.append(child_node)

    def to_adjacency_list(self):
        adjacencies = []
        stack = [(self, None)]

        while stack:
            node, parent = stack.pop()

            adjacencies.append((node.name, parent.name if parent else None))
            for child in reversed(node.children):
                stack.append((child, node))

        return adjacencies

    def to_materialized_path(self, prefix=''):
        paths = [f"{prefix}{self.name}" if prefix else f"{self.name}"]
        for child in self.children:
            paths.extend(child.to_materialized_path(f"{paths[-1]}."))
        return paths

animals = Node("Animals")
herbivores = Node("Herbivores")
hunters = Node("Hunters")
cow = Node("Cow")
horse = Node("Horse")
wolf = Node("Wolf")
fox = Node("Fox")

animals.add_child(herbivores)
animals.add_child(hunters)
herbivores.add_child(cow)
hunters.add_child(wolf)
hunters.add_child(fox)
herbivores.add_child(horse)

def adjacency_to_materialized(adjs):
    nodes = {}
    for name, parent_name in adjs:
        nodes[name] = {'parent': parent_name}

    materialized_paths = []
    for name in nodes.keys():
        current = name
        path = []
        while True:
            path.insert(0, current)
            parent = nodes[current]['parent']
            if parent is None:
                break
            current = parent
        materialized_paths.append('.'.join(path))
    return materialized_paths

def materialized_to_adjacency(paths):
    adjacency_list = []
    for path in paths:
        parts = path.split('.')
        for i in range(len(parts)):
            child = parts[i]
            parent = parts[i-1] if i > 0 else None
            adjacency_list.append((child, parent))
    return list(set(adjacency_list))

adjacency_list = animals.to_adjacency_list()
print(adjacency_list)

converted_materialized = adjacency_to_materialized(adjacency_list)
print(converted_materialized)

materialized_paths = converted_materialized

converted_adjacency = materialized_to_adjacency(materialized_paths)
print(converted_adjacency)
