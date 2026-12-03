import pgzrun

TITLE = "Quiz Demolisher"
WIDTH = 870
HEIGHT = 650

# UI Boxes
marquee_box = Rect(0, 0, 880, 80)
question_box = Rect(20, 100, 650, 150)
timer_box = Rect(700, 100, 150, 150)
answer_box1 = Rect(20, 270, 300, 150)
answer_box2 = Rect(370, 270, 300, 150)
answer_box3 = Rect(20, 450, 300, 150)
answer_box4 = Rect(370, 450, 300, 150)
skip_box = Rect(700, 270, 150, 330)

answer_boxes = [answer_box1, answer_box2, answer_box3, answer_box4]

# Game variables
score = 0
time_left = 10
questions = []
question_index = 0
question_count = 0
is_game_over = False
question = []
marquee_message = ""

question_file_name = "questions.txt"

# --------------------------------------------------------

def read_question_file():
    global questions, question_count
    with open(question_file_name, "r") as file:
        for q in file:
            questions.append(q.strip())
    question_count = len(questions)

def read_next_question():
    global question_index
    question_index += 1

    if not questions:
        return ["No questions left", "-", "-", "-", "-", "5"]

    text = questions.pop(0)
    return text.split(",")

# --------------------------------------------------------

def draw():
    screen.clear()
    screen.fill("black")

    # Draw boxes
    screen.draw.filled_rect(marquee_box, "black")
    screen.draw.filled_rect(question_box, "navy blue")
    screen.draw.filled_rect(timer_box, "navy blue")
    screen.draw.filled_rect(skip_box, "dark green")

    for box in answer_boxes:
        screen.draw.filled_rect(box, "dark orange")

    # Marquee text
    marquee_text = f"Welcome To Quiz Demolisher.......   Q: {question_index} of {question_count}"
    screen.draw.textbox(marquee_text, marquee_box, color="white")

    # Timer
    screen.draw.textbox(str(time_left), timer_box, color="white", shadow=(1, 1), scolor="grey")

    # Skip text
    screen.draw.textbox("SKIP", skip_box, color="black", angle=-90)

    # Question
    screen.draw.textbox(question[0], question_box, color="white", shadow=(1, 1), scolor="grey")

    # Answers
    for i, box in enumerate(answer_boxes):
        screen.draw.textbox(question[i + 1], box, color="black")

# --------------------------------------------------------

def update():
    move_marquee()

def move_marquee():
    marquee_box.x -= 2
    if marquee_box.right < 0:
        marquee_box.left = WIDTH

# --------------------------------------------------------

def on_mouse_down(pos):
    global question

    if is_game_over:
        return

    # Check answer boxes
    for i, box in enumerate(answer_boxes, start=1):
        if box.collidepoint(pos):
            correct_ans = int(question[5])

            if i == correct_ans:
                correct_answer()
            else:
                game_over()
            return

    # Skip
    if skip_box.collidepoint(pos):
        skip_question()

# --------------------------------------------------------

def correct_answer():
    global score, time_left, question

    score += 1

    if questions:
        question = read_next_question()
        time_left = 12
    else:
        game_over()

def skip_question():
    global time_left, question

    if questions and not is_game_over:
        question = read_next_question()
        time_left = 12
    else:
        game_over()

# --------------------------------------------------------

def game_over():
    global is_game_over, time_left, question

    is_game_over = True
    time_left = 0
    msg = f"Game Over!\nYou got {score} correct!"
    question = [msg, "-", "-", "-", "-", "5"]

# --------------------------------------------------------

def update_time_left():
    global time_left
    if not is_game_over:
        if time_left > 0:
            time_left -= 1
        else:
            game_over()

# --------------------------------------------------------

read_question_file()
question = read_next_question()
clock.schedule_interval(update_time_left, 1)

pgzrun.go()
