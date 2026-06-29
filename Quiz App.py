import tkinter as tk
from tkinter import messagebox

# Вопросы викторины
questions = [
    {
        "question": "Столица Франции?",
        "options": ["Берлин", "Париж", "Лондон", "Рим"],
        "answer": "Париж"
    },
    {
        "question": "Сколько будет 5 × 6?",
        "options": ["30", "25", "35", "40"],
        "answer": "30"
    },
    {
        "question": "Какой язык программирования мы используем?",
        "options": ["Java", "Python", "C++", "PHP"],
        "answer": "Python"
    }
]

current = 0
score = 0


def next_question():
    global current

    if current < len(questions):
        q = questions[current]
        question_label.config(text=q["question"])
        selected.set(None)

        for i in range(4):
            buttons[i].config(text=q["options"][i], value=q["options"][i])
    else:
        messagebox.showinfo(
            "Результат",
            f"Викторина окончена!\nВаш результат: {score}/{len(questions)}"
        )
        root.destroy()


def check_answer():
    global current, score

    if selected.get() == "":
        messagebox.showwarning("Ошибка", "Выберите ответ!")
        return

    if selected.get() == questions[current]["answer"]:
        score += 1

    current += 1
    next_question()


# Главное окно
root = tk.Tk()
root.title("Викторина")
root.geometry("500x350")

question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=450)
question_label.pack(pady=20)

selected = tk.StringVar(value="")

buttons = []

for i in range(4):
    rb = tk.Radiobutton(
        root,
        text="",
        variable=selected,
        value="",
        font=("Arial", 13)
    )
    rb.pack(anchor="w", padx=40)
    buttons.append(rb)

submit_button = tk.Button(
    root,
    text="Ответить",
    font=("Arial", 14),
    command=check_answer
)
submit_button.pack(pady=20)

next_question()

root.mainloop()