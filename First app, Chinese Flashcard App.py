import customtkinter as ctk
from random import randint

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title('Yuhong Chen-Chinese Language Flashcards')
root.iconbitmap()
root.geometry("900x700")

main_frame = ctk.CTkFrame(
    root,
    corner_radius=20
)

main_frame.pack(
    padx=40,
    pady=30,
    fill="both",
    expand=True
)

title_label =ctk.CTkLabel(
    main_frame,
    text="Chinese Flashcards",
    font=("Segoe UI", 56, "bold")
    )
title_label.pack(pady=(20, 10))

subtitle = ctk.CTkLabel(
    main_frame,
    text="Translate the Chinese word into English",
    font=("Segoe UI", 14),
    text_color="lightgray"
    )

subtitle.pack(pady=(0, 15))

stats_frame = ctk.CTkFrame(main_frame)
stats_frame.pack(pady=10)

progress_bar = ctk.CTkProgressBar(
    main_frame,
    width=400
)

progress_bar.pack(pady=15)
progress_bar.set(0)


footer = ctk.CTkLabel(
    main_frame,
    text="Created by Yuhong Chen",
    font=("Segoe UI", 12),
    text_color="gray"
)
footer.pack(side="bottom", pady=10)

           
everyday_words= [
    (("Hello"), ("你好")),
    (("Goodbye"), ("再见")),
    (("Please"), ("请")),
    (("Yes"), ("是")),
    (("No"), ("不")),
    (("Thank you"), ("谢谢")),
    (("Sorry"), ("对不起"))
]
    
people=[
    (("Friend"), ("朋友")),
    (("Family"), ("家人")),
    (("Mother"), ("妈妈")),
    (("Father"), ("爸爸")),
    (("Brother"), ("哥哥")),
    (("Sister"), ("姐姐")),
    (("Child"), ("孩子")),
    (("Teacher"), ("老师")),
    (("Student"), ("学生"))
]

school=[
    (("School"), ("学校")),
    (("Book"), ("书")),
    (("Pen"), ("笔"))
]

electronics=[
    (("Computer"), ("电脑")),
    (("Phone"), ("手机"))
]

furniture=[
    (("House"), ("房子")),
    (("Door"), ("门")),
    (("Window"), ("窗户")),
    (("Table"), ("桌子")),
    (("Chair"), ("椅子")),
]

food=[
   (("Water"), ("水")),
    (("Food"), ("食物")),
]

word = everyday_words
count=len(word)

category = ctk.StringVar(value="Everyday Words")

def change_category(choice):
    global word, count
    
    if choice == "Everyday Words":
        word = everyday_words
        
    elif choice == "People":
        word = people
        
    elif choice == "School":
        word = school
        
    elif choice == "Electronics":
        word = electronics
        
    elif choice == "Furniture":
        word = furniture
        
    elif choice == "Food":
        word = food
        
    count = len(word)
    
    next()
    
category_menu = ctk.CTkOptionMenu(
    stats_frame,
    values=["Everyday Words", "People", "School", "Electronics", "Furniture", "Food"],
    variable=category,
    command=change_category
)
category_menu.pack(side="left", padx=10)

score_label = ctk.CTkLabel(
    stats_frame,
    text="Score 0/0",
    font=("Segoe UI", 14)
    )

score_label.pack(side="left", padx=10)

score = 0
attempts = 0
answered=False

streak= 0
streak_label =ctk.CTkLabel(
    stats_frame,
    text="🔥 Streak: 0",
    font=("Segoe UI", 14)
)
streak_label.pack(side="left", padx=10)


    
def next():
    global hinter, hint_count, answered
    answer_label.configure(text="")
    my_entry.delete(0, "end")
    hint_label.configure(text="")
    hinter=""
    hint_count=0
    answered = False
                      
    global random_word
    random_word = randint(0, count-1)
    chinese_word.configure(text=word[random_word][1])

def answer():
    global score, attempts, answered
    if answered:
        return
    
    attempts+= 1
    answered = True
    
    if my_entry.get().capitalize() == word[random_word][0]:
        score+=1
        
        answer_label.configure(text=f"✅Correct! {word[random_word][1]} means {word[random_word][0]}",
                               text_color="lightgreen"
                               )
    
        root.after(1500, next)
    else:
        answer_label.configure(
            text=f"❌ Incorrect! {word[random_word][1]} does not mean {my_entry.get().capitalize()}",
            text_color="tomato"
        )
        
    percentage = round((score / attempts) *100)
    
    score_label.configure(
        text=f"Score : {score}/{attempts} ({percentage}%)"
        )
    progress_bar.set(score / attempts)
    
hinter=""
hint_count=0
def hint():
    global hint_count
    global hinter
    
    if hint_count < len(word[random_word][0])-1:
        hinter=hinter + word[random_word][0][hint_count]
        hint_label.configure(text=hinter)
        hint_count +=1
        
flashcard_frame = ctk.CTkFrame(
    main_frame,
    corner_radius = 15
)

flashcard_frame.pack(
    pady=15,
    padx=50,
    fill="x"
)
        
chinese_word = ctk.CTkLabel(
    flashcard_frame,
    text="",
    font=("Segoe UI", 72, "bold")
    )

chinese_word.pack(pady=(20, 10))

answer_label=ctk.CTkLabel(main_frame, text="")
answer_label.pack(pady=20)

my_entry = ctk.CTkEntry(
    main_frame,
    width=350,
    height=40,
    font=("Segoe UI", 18),
    placeholder_text="Type your answer here..."
    )
my_entry.pack(pady=(10, 15))

button_frame = ctk.CTkFrame(main_frame)
button_frame.pack(pady=20)
                 
answer_button = ctk.CTkButton(
    button_frame,
    text="✅Check",
    command=answer,
    width=120,
    height=40
    )
answer_button.grid(row=0, column=0, padx=20)
                 
next_button = ctk.CTkButton(
    button_frame,
    text="➡Next",
    command=next,
    width=120,
    height=40
    )
next_button.grid(row=0, column=1,)
                 
hint_button = ctk.CTkButton(
    button_frame,
    text="✨Hint",
    command=hint,
    width=120,
    height=40
    )
hint_button.grid(row=0, column=2, padx=20)
                 
hint_label=ctk.CTkLabel(main_frame,text="")
hint_label.pack(pady=20)

root.bind("<Return>", lambda event:
          answer())

next()
root.mainloop()