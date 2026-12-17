from tkinter import *
from random import randint

root = Tk()
root.title('Yuhong Chen-Chinese Language Flashcards')
root.iconbitmap()
root.geometry("550x410")
           
word = [
    (("Hello"), ("你好")),
    (("Goodbye"), ("再见")),
    (("Yes"), ("是")),
    (("No"), ("不")),
    (("Please"), ("请")),
    (("Thank you"), ("谢谢")),
    (("Sorry"), ("对不起")),
    (("Friend"), ("朋友")),
    (("Family"), ("家人")),
    (("Mother"), ("妈妈")),
    (("Father"), ("爸爸")),
    (("Brother"), ("哥哥")),
    (("Sister"), ("姐姐")),
    (("Child"), ("孩子")),
    (("Teacher"), ("老师")),
    (("Student"), ("学生")),
    (("School"), ("学校")),
    (("Book"), ("书")),
    (("Pen"), ("笔")),
    (("Computer"), ("电脑")),
    (("Phone"), ("手机")),
    (("House"), ("房子")),
    (("Door"), ("门")),
    (("Window"), ("窗户")),
    (("Table"), ("桌子")),
    (("Chair"), ("椅子")),
    (("Water"), ("水")),
    (("Food"), ("食物")),
]

count=len(word)

def next():
    global hinter, hint_count
    answer_label.config(text="")
    my_entry.delete(0, END)
    hint_label.config(text="")
    hinter=""
    hint_count=0
                      
    global random_word
    random_word = randint(0, count-1)
    chinese_word.config(text=word[random_word][1])

def answer():
    if my_entry.get().capitalize() == word[random_word][0]:
        answer_label.config(text=f"Correct! {word[random_word][1]} is {word[random_word][0]}")
    else:
        answer_label.config(text=f"Inorrect! {word[random_word][1]} is not {my_entry.get().capitalize()}")
        
hinter=""
hint_count=0
def hint():
    global hint_count
    global hinter
    
    if hint_count < len(word[random_word][0]):
        hinter=hinter + word[random_word][0][hint_count]
        hint_label.config(text=hinter)
        hint_count +=1
        
chinese_word = Label(root, text="", font=("Helvetica", 36))
chinese_word.pack(pady=50)

answer_label=Label(root, text="")
answer_label.pack(pady=20)

my_entry = Entry(root, font=("Helvetica", 18))
my_entry.pack(pady=20)

button_frame = Frame(root)
button_frame.pack(pady=20)
                 
answer_button = Button(button_frame, text="Answer", command=answer)
answer_button.grid(row=0, column=0, padx=20)
                 
next_button = Button(button_frame, text="Next", command=next)
next_button.grid(row=0, column=1,)
                 
hint_button = Button(button_frame, text="Hint", command=hint)
hint_button.grid(row=0, column=2, padx=20)
                 
hint_label=Label(root,text="")
hint_label.pack(pady=20)

next()
root.mainloop()
