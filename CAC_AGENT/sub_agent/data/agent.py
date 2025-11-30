from google.adk.agents.parallel_agent import ParallelAgent
from ...config.constants import GEMINI_FLASH
from ..alex.agent import alex_agent
from ..readi.agent import readi_agent

data_agent = ParallelAgent(    
    name='data_agent',
    sub_agents=[alex_agent, readi_agent],    
)
