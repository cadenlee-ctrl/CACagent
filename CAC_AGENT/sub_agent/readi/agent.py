from google.adk.agents.llm_agent import Agent
from ...config.constants import GEMINI_FLASH
from .tool import fetch_readi_data


readi_agent = Agent(
    model=GEMINI_FLASH,
    name='readi_agent',
    description='래디 관련 API 를 호출하여 e-learning 데이터를 취합하는 에이전트',
    instruction=
    '1. 래디 관련 API 를 호출하여 e-learning 데이터를 취합한다. ' 
    '2. 호출된 데이터를 가공하여 다음 에이전트에게 전달한다.',
    output_key='readi_data',
    tools=[fetch_readi_data]
)
