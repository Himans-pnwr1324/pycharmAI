# Fuzzy Student Performance Controller with Range Comments
def performance(att, marks, ass):
    # ========== ATTENDANCE RANGES ==========
    # LOW:     0% to 50%
    # MEDIUM: 40% to 80%
    # HIGH:   70% to 100%

    att_low = max(0, min(1, (50 - att) / 50))
    att_med = max(0, min(1, (att - 40) / 40, (80 - att) / 40))
    att_high = max(0, min(1, (att - 70) / 30))

    # ========== MARKS RANGES ==========
    # LOW:     0% to 40%
    # MEDIUM: 30% to 70%
    # HIGH:   60% to 100%

    m_low = max(0, min(1, (40 - marks) / 40))
    m_med = max(0, min(1, (marks - 30) / 40, (70 - marks) / 40))
    m_high = max(0, min(1, (marks - 60) / 40))

    # ========== ASSIGNMENTS RANGES ==========
    # LOW:     0% to 50%
    # MEDIUM: 40% to 80%
    # HIGH:   70% to 100%

    a_low = max(0, min(1, (50 - ass) / 50))
    a_med = max(0, min(1, (ass - 40) / 40, (80 - ass) / 40))
    a_high = max(0, min(1, (ass - 70) / 30))

    # ========== RULES ==========
    excellent = min(att_high, m_high, a_high)
    good = min(att_med, m_med, a_med)
    poor = max(att_low, m_low, a_low)
    average = max(0, 1 - max(att_low, m_low, a_low))

    # ========== DEFUZZIFICATION ==========
    total = excellent + good + average + poor
    if total == 0:
        return 50

    score = (excellent * 90 + good * 70 + average * 55 + poor * 40) / total
    return round(score)


a = float(input("Attendance (%): "))
m = float(input("Marks (%): "))
asg = float(input("Assignments (%): "))

score = performance(a, m, asg)
print(f"\nFuzzy Score: {score}")