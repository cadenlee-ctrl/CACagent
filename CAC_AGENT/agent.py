from google.adk.agents.sequential_agent import SequentialAgent
from .config.constants import GEMINI_FLASH
from .sub_agent.data.agent import data_agent
from .sub_agent.analysis.agent import analysis_agent

root_agent = SequentialAgent(
    name='root_agent',
    sub_agents=[data_agent, analysis_agent],
)
