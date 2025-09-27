import math

def topsis_score(user_skills, job_skills):
    """
    user_skills: dict điểm trung bình từ khảo sát
    job_skills: dict trọng số kỹ năng theo vị trí ứng tuyển
    """
    scores = {}
    for skill, weight in job_skills.items():
        user_val = user_skills.get(skill, 0)
        # điểm tương đối = mức độ hiện có / mức độ yêu cầu
        ratio = user_val / weight if weight > 0 else 0
        scores[skill] = round(ratio, 3)

    # Sắp xếp top 5 kỹ năng cần học (thấp nhất → cần học nhất)
    sorted_skills = sorted(scores.items(), key=lambda x: x[1])
    return sorted_skills[:5]
