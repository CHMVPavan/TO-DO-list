from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("To-Do list")
root.geometry("450x400")
root.config(background="#A2D77C" )

l = Label(root,text="TO-DO list",font=("arial",20,"bold"),background="#A2D77C")
l.grid(row = 0 ,column=2,columnspan=2)

def task():
    value = task_entry.get().strip()
    if not value:
        messagebox.showwarning("Input required", "Please enter a task.")
        return
    n.append(value)
    
    task_listbox.insert(END, value)
    task_entry.delete(0, END)

def remove():
    selection = task_listbox.curselection()
    if selection:
        index = selection[0]
        r = task_listbox.get(index)
        if r in n:
            n.remove(r)
            task_listbox.delete(index)
            con = str(len(n))
        if con=="0":
             new_task_res.config(text = "FINNALY YOU COMPLETED YOUR ALL TASKS🔥🐦‍🔥"+"\n"+"GOOD JOB BROO....🫡")
        else:
            new_task_res.config(text = "Just you need to complete only>>"+con)
        
        


def clear_all():
    task_listbox.delete(0, END)
    n.clear()
    new_task_res.config(text="")

task_lable = Label(root,text="Enter tasks to do>",background="#A2D77C")
task_lable.grid(row=1,column=1,padx=0)
task_entry = Entry(root,font=("arial",14),background="gray",fg="orange")
task_entry.grid(row=1,column=2,padx=0)

n = []


ad_btn = Button(root,text="add to list",command=task,background="skyblue",activebackground="orange")
ad_btn.grid(row = 2,column=2)

c_lable = Label(root,text="These are the tasks you need to complete",font=("roboto",10),background="#A2D77C").grid(row=7,column=2,columnspan=2)

task_listbox = Listbox(root, height=8, width=35,background="light blue",font=("poppins",10,"bold"),fg="purple")
task_listbox.grid(row=8,column=2)

del_task = Button(root,text="remove completed task",command=remove,background="skyblue",activebackground="yellow")
del_task.grid(row=10,column=2)


clear_tasks = Button(root,text="reset the tasks?",command=clear_all,background="skyblue",activebackground="red")
clear_tasks.grid(row=18,column= 2)


new_task = Label(root,text="remaining tasks are>>",background="#A2D77C")
new_task.grid(row=15,column=2)
new_task_res = Label(root,font=("arial,10,bold"),background="#A2D77C")
new_task_res.grid(row=16 ,column=2,columnspan=2)


root.mainloop()