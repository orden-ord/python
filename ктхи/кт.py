from tkinter import *
from tkinter import messagebox

root = Tk() 
root.title("to-do list")
root.geometry("350x500") 
label = Label(text="to-do list") 
label.pack()

entry = Entry() 
entry.pack()

listbox = Listbox(root)

def add_Task():
    if entry.get() == "":
        return
    else:
        task = entry.get()
        listbox.insert(END, task)
        entry.delete(0, END)

submit = Button(text="Подтвердить", command=add_Task) 
submit.pack()

listbox.pack()


def delete_task():
    index = listbox.curselection()
    
    if index =="":
        return
    else:
        listbox.delete(index)



delete = Button(text="Удалить", command=delete_task)
delete.pack()

def readTask():
    index = listbox.curselection()
    if not index:
        return
    else:
        task = listbox.get(index)
        messagebox.showinfo("задача:", task)

read= Button(text ="Прочитать задачу", command = readTask)
read.pack()

mainloop()