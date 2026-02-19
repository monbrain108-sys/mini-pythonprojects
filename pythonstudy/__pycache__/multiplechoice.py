from Question import Question
question_prompts = [
    "what is 4/2?\n a) 1\n b) 2\n c) 4\n\n",
    "what is the magnitude of -5\n a) 5\n b) 4\n c) 9-5\n\n",
    "what is the square root of 9?\n a) 4\n b) 3\n c) 6\n\n",
]

Questions = [
    Question(question_prompts[0], "b"),
    Question(question_prompts[1], "a"),
    Question(question_prompts[2], "b"),


]






def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print("You got " + str(score) + "/" + str(len(questions)) + " Correct")

run_test(Questions)

