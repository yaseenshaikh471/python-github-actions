name = "Alex"
scores = [85, 92, 78]

# 2. Function
def check_average(student_name, score_list):
    average = sum(score_list) / len(score_list)
    print(f"Student: {student_name}")
    print(f"Average Score: {average:.1f}")

    # 3. Condition (If/Else)
    if average >= 80:
        print("Result: Great job!")
    else:
        print("Result: Keep practicing!")