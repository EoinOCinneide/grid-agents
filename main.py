from agents.random_agent import RandomAgent
from environment.grid import Grid
from environment.simulation import Simulation
from environment.resource import Resource

def main():
    grid = Grid(width=5, height=5)

    agents = [
        RandomAgent(agent_id=1),
        RandomAgent(agent_id=2),
    ]

    grid.add_agent(1, (0,0))
    grid.add_agent(2, (4,4))

    grid.add_resource(Resource((2,2)))
    grid.add_resource(Resource((1,3)))
    grid.add_resource(Resource((3,1)))

    sim = Simulation(grid, agents)

    for step in range(10):
        print(f"Step {step}")
        print(grid)
        sim.step()
        print()

if __name__ == "__main__":
    main()