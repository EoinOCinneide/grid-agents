from environment.actions import Action
from environment.observation import Observation

class Simulation:
    def __init__(self, grid, agents):
        self.grid = grid
        self.agents = agents
    
    def step(self):
        for agent in self.agents:
            position = self.grid.agent_positions[agent.agent_id]
            observation = Observation(self.grid, position)
            agent.observe(observation)
            action = agent.act()
            self._apply_action(agent, action)
    
    def _apply_action(self, agent, action):
        position = self.grid.agent_positions[agent.agent_id]

        if action == Action.COLLECT:
            resource = self.grid.resource_at(position)
            if resource:
                self.grid.remove_resource_at(position)
            return
        
        x, y = position
        if action == Action.UP:
            new_pos = (x, y-1)
        elif action == Action.DOWN:
            new_pos = (x, y+1)
        elif action == Action.LEFT:
            new_pos = (x-1, y)
        elif action == Action.RIGHT:
            new_pos = (x+1, y)
        else:
            return

        if self.grid.in_bounds(new_pos):
            self.grid.move_agent(agent.agent_id, new_pos)
        