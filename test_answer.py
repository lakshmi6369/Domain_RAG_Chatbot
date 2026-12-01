
from answer_generator import generate_answer

context = """
Source: sample.pdf
Page: 1
Content: Students must maintain 75% attendance
to attend semester examinations.
"""

question = "What is the minimum attendance required?"

answer = generate_answer(context, question)

print("\n===== CHATBOT ANSWER =====")
print(answer)
