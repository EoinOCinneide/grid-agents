from abc import ABC, abstractmethod

class Agent(ABC):
    def __init__(self, agent_id: int):
        self.agent_id = agent_id

    @abstractmethod
    def observe(self, observation):
        """
        Recieve information about the environment.
        """
        pass
    
    @abstractmethod
    def act(self):
        """
        Decide on an action to take.
        """
        pass