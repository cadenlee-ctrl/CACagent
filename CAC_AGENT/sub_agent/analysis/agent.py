from google.adk.agents.llm_agent import Agent
from ...config.constants import GEMINI_FLASH


analysis_agent = Agent(
    model=GEMINI_FLASH,
    name='analysis_agent',
    description='알렉스와 래디 데이터를 통합 분석하여 상담 내용을 생성하는 에이전트',
    instruction=
    '1. {alex_data}와 {readi_data}를 입력받아 종합적으로 분석한다. '
    '2. 학생의 강점과 약점을 파악한다. '
    '3. 독서량, e-learning 학습 패턴을 분석한다. '
    '4. 구체적이고 실용적인 상담 내용을 한글로 작성한다. '
    '5. 분석 결과를 구조화된 형태로 정리하여 다음 에이전트에게 전달한다.'
    '전달받은 {alex_data}와 {readi_data} 를 노출한다.'
    
    
)
