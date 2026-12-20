def grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def report_card(name, *marks):
    total = sum(marks)
    average = round(total / len(marks), 1)
    letter_grade = grade(average)
    return f"{name}: total {total}, average {average}, grade {letter_grade}"


print(report_card("Ayesha", 78, 85, 92))


