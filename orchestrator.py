class Orchestrator:
    def __init__(self):
        self.agents = {}

    def register_agent(self, agent):
        self.agents[agent.name] = agent

    def send_task(self, agent_name, task):
        return self.agents[agent_name].handle(task)
