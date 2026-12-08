
from app.services.retrieval.retriever import search_project
from app.services.agent.terminal_agent import generate_terminal_command

class AgentRegistry:

    def __init__(self):
        self._agents = {}

    def register(self, name: str, handler):
        self._agents[name] = handler

    def get(self, name: str):
        if name not in self._agents:
            raise ValueError(f"Agent not registered: {name}")

        return self._agents[name]

    def list_agents(self):
        return list(self._agents.keys())


agent_registry = AgentRegistry()

agent_registry.register(
    name="project_rag",
    handler=search_project
)
agent_registry.register(
    name="terminal",
    handler=generate_terminal_command
)
