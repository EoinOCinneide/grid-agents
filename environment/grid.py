class Grid:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.agent_positions = {}
    
    def add_agent(self, agent_id: int, position: tuple[int, int]):
        self.agent_positions[agent_id] = position

    def move_agent(self, agent_id: int, new_position: tuple[int, int]):
        self.agent_positions[agent_id] = new_position

    def in_bounds(self, position: tuple[int, int]) -> bool:
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height

    def __str__(self):
        grid = [["." for _ in range(self.width)] for _ in range(self.height)]
        for agent_id, (x, y) in self.agent_positions.items():
            grid[y][x] = "A"
        return "\n".join(" ".join(row) for row in grid)