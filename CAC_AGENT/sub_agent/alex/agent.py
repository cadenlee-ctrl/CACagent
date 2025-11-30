from google.adk.agents.llm_agent import Agent
from ...config.constants import GEMINI_FLASH
from .tool import fetch_alex_data


alex_agent = Agent(
    model=GEMINI_FLASH,
    name='alex_agent',
    description='알렉스 관련 API 를 호출하여 데이터를 취합하는 에이전트',
    instruction=
    '1. 알렉스 관련 API 를 호출하여 데이터를 취합한다. ' 
    '2. 호출된 데이터를 가공하여 다음 에이전트에게 전달한다.',
    output_key='alex_data',
    tools=[fetch_alex_data]
)
