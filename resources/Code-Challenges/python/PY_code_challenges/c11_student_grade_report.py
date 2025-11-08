# -----------------------------------------------------------------
# Challenge: 11_student_grade_report
# Prompt:
# Write a function called `student_grade_report` that takes a dictionary where 
# the keys are student names (strings) and the values are lists of their test scores (integers).  
#
# The function should return a **formatted report string** that includes:
# 1. Each student's name.
# 2. Their average score (rounded to 2 decimal places).
# 3. Their highest and lowest score.
# 4. Their letter grade based on the average:
#    - A: 90-100  
#    - B: 80-89  
#    - C: 70-79  
#    - D: 60-69  
#    - F: below 60
#
# The report for each student should be on a new line in this format:
# "_Name_: Average = _avg_, High = _high_, Low = _low_, Grade = _letter_"
#
# Example input:
# students = {
#     "Alice": [95, 85, 92],
#     "Bob": [70, 80, 65],
#     "Charlie": [50, 60, 55]
# }
#
# Example function call:
# student_grade_report(students)
#
# Expected output:
# "Alice: Average = 90.67, High = 95, Low = 85, Grade = A
# Bob: Average = 71.67, High = 80, Low = 65, Grade = C
# Charlie: Average = 55.0, High = 60, Low = 50, Grade = F"
# -----------------------------------------------------------------

def student_grade_report(students):
    def determine_letter_grade(avg):
        if avg >= 90: return "A"
        if avg >= 80: return "B"
        if avg >= 70: return "C"
        if avg >= 60: return "D"
        return "F"

    def fmt_avg(x):
        s = f"{x:.2f}".rstrip('0').rstrip('.')
        if '.' not in s:
            s += ".0"
        return s

    lines = []
    for name, scores in students.items():
        if scores:
            avg = sum(scores) / len(scores)
            hi = max(scores)
            lo = min(scores)
        else:
            avg = 0.0
            hi = None
            lo = None

        grade = determine_letter_grade(avg)
        line = (
            f"{name}: "
            f"Average = {fmt_avg(avg)}, "
            f"High = {hi}, "
            f"Low = {lo}, "
            f"Grade = {grade}"
        )
        lines.append(line)
    return "\n".join(lines)
    print (student_grade_report(students))
