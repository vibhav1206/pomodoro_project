
from  tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps=0
update =None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_button():
    global  update,reps
    window.after_cancel(update)
    canvas.itemconfig(timer,text="00:00")
    reps=0
    check_lab.config(text="")
    time.config(text="Timer",foreground=GREEN)

# ---------------------------- TIMER MECHANISM ------------------------------- # 

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):
    count_min = count//60
    count_sec = count%60
    if count_sec<10:
        count_sec=f"0{count_sec}"
    canvas.itemconfig(timer,text=f"{count_min}:{count_sec}")
    if count>0:
        global  update
        update= window.after(1000,count_down,count-1)
    else :
        start_count()
        work_session= reps//2
        mark=""
        for _ in range(work_session):
            mark+="✔"

        check_lab.config(text=mark)

def start_count():
    global  reps
    reps+=1
    work_sec=WORK_MIN*60
    break_short = SHORT_BREAK_MIN*60
    break_long = LONG_BREAK_MIN*60
    if reps%8==0 :
        time.config(text="LONG BREAK",foreground="red")
        count_down(break_long)
    elif reps%2==0:
        time.config(text="Short Break",foreground="pink")
        count_down(break_short)
    else :
        time.config(text="Work",foreground="blue")
        count_down(work_sec)


# --------------------- ------- UI SETUP ------------------------------- #

window=Tk()
window.title("TOMATO")
window.config(padx=100,pady=50,background=YELLOW)
canvas=Canvas(width=200,height=223,bg=YELLOW,highlightthickness=0)
img= PhotoImage(file="tomato.png")

time= Label(text="Timer",font=(FONT_NAME,50,"bold"),foreground=GREEN,background=YELLOW)
time.grid(column=1,row=0)
canvas.create_image(100,112,image=img)
timer = canvas.create_text(100,130,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))

canvas.grid(column=1,row=1)

start_but= Button(text="Start",background=YELLOW,bd=0,command=start_count)
start_but.grid(column=0,row=2)

reset_but= Button(text="Reset",background=YELLOW,bd=0,command=reset_button)
reset_but.grid(column=2,row=2)

check_lab=Label(background=YELLOW,foreground=GREEN)
check_lab.grid(column=1,row=2)

window.mainloop()