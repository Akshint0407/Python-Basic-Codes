student_scores = [150, 142, 185, 120, 171, 184, 59, 68, 199, 78, 69, 89 ]

max_score = 0
for score in student_scores:
    if score > max_score:
        max_score = score

print(max_score)