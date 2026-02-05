from agents.base_agent import Agent
from environment.grid import Grid
from environment.simulation import Simulation
from environment.actions import Action

class DummyAgent(Agent):
    def observe(self, observation):
        pass
    
    def act(self):
        return Action.RIGHT

def main():
    grid = Grid(width=5, height=5)
    agent = DummyAgent(agent_id=1)

    grid.add_agent(agent.agent_id, (0,0))

    sim = Simulation(grid, [agent])

    for step in range(5):
        print(f"Step {step}")
        print(grid)
        sim.step()
        print()

if __name__ == "__main__":
    main()