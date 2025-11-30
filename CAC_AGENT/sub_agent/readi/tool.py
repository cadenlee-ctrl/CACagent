"""래디 e-learning 데이터 조회 Tool"""
from datetime import datetime


def fetch_readi_data(student_id: str) -> dict:
    """
    래디 e-learning 데이터를 조회하는 함수
    
    Args:
        student_id: 학생 ID
        
    Returns:
        dict: 래디 e-learning 데이터
    """
    # 임의 데이터 반환
    return {
        "student_id": student_id,
        "platform": "READI E-Learning",
        "completed_courses": 12,
        "total_courses": 20,
        "average_score": 88.3,
        "current_courses": ["Python Programming", "Data Structures", "Web Development"],
        "completed_certifications": ["Basic Programming", "HTML/CSS Fundamentals"],
        "study_time_hours": 145,
        "last_login": datetime.now().isoformat()
    }
