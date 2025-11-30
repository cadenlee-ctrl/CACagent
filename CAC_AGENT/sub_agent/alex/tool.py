"""알렉스 학습 데이터 조회 Tool"""
from datetime import datetime


def fetch_alex_data(student_id: str) -> dict:
    """
    알렉스 학습 데이터를 조회하는 함수
    
    Args:
        student_id: 학생 ID
        
    Returns:
        dict: 알렉스 학습 데이터
    """
    # 임의 데이터 반환
    return {
        "student_id": student_id,
        "subject": "comprehensive",
        "completed_lessons": 45,
        "total_lessons": 60,
        "average_score": 82.5,
        "weak_topics": ["quadratic equations", "function graphs"],
        "strong_topics": ["linear equations", "geometric properties"],
        "last_activity": datetime.now().isoformat()
    }
