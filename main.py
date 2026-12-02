
# import models
import tkinter as tk
from models import Task, ToDoList,show_date_time
from tkinter import messagebox
from datetime import date

def add_task():
    title = title_entry.get()
    priority = priority_entry.get()

    if not title.strip():
        messagebox.showwarning("هشدار", "عنوان تسک را وارد کنید")
        return

    task = Task(title, priority)

    todo.add_task(task)

    add_listbox.insert(tk.END, str(task))
# خالی کردن فرم ها
    title_entry.delete(0, tk.END)
    priority_entry.delete(0, tk.END)


def list_by_date():
    search_date = date.fromisoformat(search_date_entry.get())

    tasks = todo.list_by_date(search_date)
    with open("search_result.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(
                f"عنوان:{task.title}|اولویت کار:{task.priority}|وضعیت:{task.is_done}|تاریخ ایجاد:{task.create_date}\n"
            )

    if not tasks:
        search_listbox.delete(0, tk.END)
        messagebox.showwarning("هشدار","جستجو نتیجه ای نداشت")

        return
    search_listbox.delete(0, tk.END)
    for task in tasks:
        search_listbox.insert(tk.END, str(task))



def save_to_file():
     tasks=todo.save_to_file("tasks.txt")
     add_listbox.delete(0,tk.END)
     messagebox.showinfo("ذخیره", "تسک‌ها ذخیره شدند.")


def load_from_file():
    # content=todo.load_from_file("tasks.txt")
    # task_listbox.delete(0,tk.END)
    # task_listbox.insert(tk.END, str(content))
    todo.tasks.clear()
    todo.load_from_file("tasks.txt")
    task_listbox.delete(0, tk.END)
    for task in todo.tasks:
        task_listbox.insert(tk.END, str(task))


def load_from_file_json():
    task_listbox.delete(0, tk.END)
    todo.load_from_file_json("tasks.txt")
    for task in todo.tasks:
        task_listbox.insert(tk.END,task)



def report_start_end_date():
    start_date=date.fromisoformat(start_date_entry.get())
    end_date=date.fromisoformat((end_date_entry.get()))
    tasks=todo.list_by_start_end_date(start_date,end_date)
    if not tasks:
        rep_listbox.delete(0,tk.END)
        messagebox.showinfo("نتیجه جستجو", "جستجو در این بازه نتیجه ای نداشت")
    for task in tasks:
        rep_listbox.insert(tk.END,str(task))









#  # ساخت فرم اصلی
# root = tk.Tk()
#
# root.title("مدیریت کارها")
# root.geometry("5000x4000")
# # ایجاد یک شی برای مدیریت تسک ها
# todo = ToDoList()
# # فعال نگه داشتن پنجره و دریافت رویدادهای گاربر
#
#datetime_label = tk.Label(root,text=show_date_time())
# datetime_label.pack()
# def update_clock():
#     datetime_label.config(text=show_date_time())
#     root.after(1000, update_clock)
#
# title_label = tk.Label(root, text="عنوان تسک:")
# title_label.pack()
#
# title_entry = tk.Entry(root)
# title_entry.pack()
#
# priority_label = tk.Label(root, text="اولویت تسک:")
# priority_label.pack()
#
# priority_entry = tk.Entry(root)
# priority_entry.pack()
#
# add_button = tk.Button(
#     root,text="افزودن تسک",command=add_task)
# add_button.pack()
#
# search_date_entry=tk.Entry(root)
# search_date_entry.pack()
#
# search_button = tk.Button(
#     root,text="جستجو تسک",command=list_by_date)
# search_button.pack()
#
# save_button = tk.Button(
#     root,text="ذخیره تسک",command=save_to_file)
# save_button.pack()
#
# load_button = tk.Button(
#     root,text="باز کردن فایل",command=load_from_file)
# load_button.pack()
#
#
# task_listbox = tk.Listbox(root, width=1500, height=100)
# task_listbox.pack()
#
# update_clock()
def show_frame(frame):
    for widget in content_frame.winfo_children():
        widget.pack_forget()

    frame.pack(fill="both", expand=True)



root = tk.Tk()
root.title("مدیریت کارها")
root.geometry("700x500")

# فریم منو
menu_frame = tk.Frame(root, bg="lightblue")
menu_frame.pack(side="right", fill="y")

menu_button = tk.Button(menu_frame, text="صفحه اصلی", bg="lightblue",command=lambda :show_frame(home_frame))
menu_button.pack(padx=20, pady=20)

view_button = tk.Button(menu_frame, text="نمایش لیست کارها", bg="lightblue",command=lambda :show_frame(list_frame))
view_button.pack(padx=20, pady=20)

add_button = tk.Button(menu_frame, text="افزودن تسک", bg="lightblue",command=lambda :show_frame(add_frame))
add_button.pack(padx=20, pady=20)

search_button = tk.Button(menu_frame, text="جستجو تسک", bg="lightblue",command=lambda :show_frame(search_frame))
search_button.pack(padx=20, pady=20)

report_button = tk.Button(menu_frame, text="گزارشگیری", bg="lightblue",command=lambda :show_frame(report_frame))
report_button.pack(padx=20, pady=20)


# فریم محتوای اصلی
content_frame = tk.Frame(root, bg="lightgreen")
content_frame.pack(side="left", fill="both", expand=True)

content_label = tk.Label(content_frame, text="نرم افزار مدیریت لیست کارها")
content_label.pack(pady=50)

content_image = tk.PhotoImage(file="image/1.png")

image_label = tk.Label(content_frame, image=content_image)
image_label.pack()

# ساخت فرم برای هر منو داخل content_frame
home_frame = tk.Frame(content_frame, bg="lightgreen")
list_frame = tk.Frame(content_frame)
add_frame = tk.Frame(content_frame)
search_frame = tk.Frame(content_frame)
report_frame = tk.Frame(content_frame)

# tk.Label(list_frame, text="لیست کارها").pack(pady=20)

main_label = tk.Label(home_frame, text="نرم افزار مدیریت لیست کارها")
main_label.pack(pady=50)

home_image = tk.PhotoImage(file="image/1.png")
main_image_label = tk.Label(home_frame, image=home_image)
main_image_label.pack()

tasks_label=tk.Label(list_frame,text="لیست کارها")
tasks_label.pack(pady=20)

tk.Label(add_frame, text="فرم افزودن تسک جدید").pack(pady=20)

tk.Label(search_frame, text="فرم جستجوی تسک").pack(pady=20)

tk.Label(report_frame, text="فرم گزارش‌گیری").pack(pady=20)

# ساخت فرم نمایش کارها
add_button = tk.Button(
list_frame,text="نمایش کارها",command=load_from_file)
add_button.pack()

datetime_label = tk.Label(list_frame,text=show_date_time())
datetime_label.pack()

task_listbox = tk.Listbox(list_frame, width=1500, height=100)
task_listbox.pack()


def update_clock(label,frame):
    label.config(text=show_date_time())
    frame.after(1000,lambda :update_clock(label,frame))

update_clock(datetime_label,list_frame)

# ساخت فرم افزودن تسک
todo = ToDoList()
# برای اینکه تسک های قبلی به لیست اضافه بشود
todo.load_from_file("tasks.txt")

datetime_add_label = tk.Label(add_frame,text=show_date_time())
datetime_add_label.pack()

update_clock(datetime_add_label,add_frame)

title_label = tk.Label(add_frame, text="عنوان تسک:")
title_label.pack()

title_entry = tk.Entry(add_frame)
title_entry.pack()

priority_label = tk.Label(add_frame, text="اولویت تسک:")
priority_label.pack()

priority_entry = tk.Entry(add_frame)
priority_entry.pack()

add_button = tk.Button(
add_frame,text="افزودن تسک",command=add_task)
add_button.pack()

add_button = tk.Button(
add_frame,text="ذخیره",command=save_to_file)
add_button.pack()

add_listbox = tk.Listbox(add_frame, width=1500, height=100)
add_listbox.pack()

# ساخت فرم جستجو

# datetime_label = tk.Label(search_frame,text=show_date_time())
# datetime_label.pack(search_frame)
#
# update_clock(add_frame)
datetime_search_label = tk.Label(search_frame,text=show_date_time())
datetime_search_label.pack()

update_clock(datetime_search_label,add_frame)

search_date_entry=tk.Entry(search_frame)
search_date_entry.pack()

search_button = tk.Button(
    search_frame,text="جستجو تسک",command=list_by_date)
search_button.pack()

search_listbox = tk.Listbox(search_frame, width=1500, height=100)
search_listbox.pack()
# ساخت فرم گزارشگیری بر اساس تاریخ شروع و پایان

start_date_lable=tk.Label(report_frame,text=" از تاریخ")
start_date_lable.pack()
start_date_entry=tk.Entry(report_frame)
start_date_entry.pack()
end_date_lable=tk.Label(report_frame,text=" تا تاریخ")
end_date_lable.pack()
end_date_entry=tk.Entry(report_frame)
end_date_entry.pack()
rep_button=tk.Button(report_frame,text="گزارشگیری",command=report_start_end_date)
rep_button.pack()
rep_listbox=tk.Listbox(report_frame, width=1500, height=100)
rep_listbox.pack()


root.mainloop()