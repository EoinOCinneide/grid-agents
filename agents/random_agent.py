import random
from agents.base_agent import Agent
from environment.actions import Action

class RandomAgent(Agent):
    def observe(self, observation):
        self.observation = observation
    
    def act(self):
        return random.choice(list(Action))