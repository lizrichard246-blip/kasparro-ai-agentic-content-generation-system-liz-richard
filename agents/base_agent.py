class BaseAgent:
    def __init__(self, name):
        self.name = name

    def handle(self, task):
        raise NotImplementedError("Agents must implement handle()")
