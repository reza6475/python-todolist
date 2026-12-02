from datetime import date,datetime
import json


class Task:
    def __init__(self, title, priority):
       self.title=title
       self.is_done=False
       self.priority=priority
       self.create_date=date.today()
       self.due_date=None

    def __str__(self):
        return f"عنوان کار:{self.title}******,اولویت کار:{self.priority}******,تاریخ ایجاد:{self.create_date}"





class ToDoList:
    def __init__(self):
        self.tasks=[]

    def __str__(self):
        if not self.tasks:
            return "هیچ کاری در فهرست وجود ندارد."

        result = ""
        for task in self.tasks:
            result += task.title + "\n"
        return result


    def add_task(self,task):
      self.tasks.append(task)

    def remove_task(self,title):
        for task in self.tasks:
            if task.title==title:
                self.tasks.remove(task)
                break

    def list_tasks(self):
      for task in self.tasks:
          print(task)

    # def list_by_date(self):
    #     sorted_list=sorted(self.tasks,key=lambda task:task.create_date)
    #     return sorted_list

    def list_by_date(self,date):
        search_list=[]
        for task in self.tasks:
            if date==task.create_date:
                search_list.append(task)
                # print (task)
        return search_list


    def list_by_start_end_date(self,start_date,end_date):
        search_list=[]
        for task in self.tasks:
            if start_date <= task.create_date <= end_date:
                search_list.append(task)
                # print (task)
        return search_list



    def save_to_file(self,filename):
        with open(filename, "w", encoding="utf-8") as file:
            for task in self.tasks:
                # file.write(str(task)+"\n")
                # برای اینکه بتوانیم رشته را به کلاس تسک تبدیل کنیم
                file.write( f"{task.title}|{task.priority}|{task.is_done}|{task.create_date}\n")



    def save_to_file_json(self, filename):
        list_task=[]
        for task in self.tasks:
            list_task.append({"title":task.title, "priority":task.priority, "is_done":task.is_done,"create_date":task.create_date.isoformat()})

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(list_task,file,ensure_ascii=False, indent=4)

    def load_from_file_json(self, filename):
        list_task = []
        with open(filename, "r", encoding="utf-8") as file:
            content = json.load(file)
            for task in content:
                list_task.append(task)
            self.tasks = list_task



    def load_from_file(self,filename):
        # with open(filename, "r", encoding="utf-8") as file:
        #      context=file.read()
        #      return context
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                title, priority, is_done, create_date = line.strip().split("|")

                # تبدیل رشته‌ها به نوع داده اصلی
                is_done = is_done == "True"
                create_date = date.fromisoformat(create_date)

                task = Task(title, priority)
                task.is_done = is_done
                task.create_date = create_date

                self.tasks.append(task)



# task1 = Task("برنامه نویسی", 2)
# list1 = ToDoList()
# list1.add_task(task1)
# task2=Task("شبکه کامپیوتری",1)
# list1.add_task(task2)
# task3=Task("پایگاه داده",3)
# list1.add_task(task3)
# # list1.remove_task(list1.tasks[1].title)
# # print(list1)
# list1.list_tasks()
# for task in list1.list_by_date():
#     print(task)
#
# list1.save_to_file("test.txt")

def show_date_time():
    current_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return current_date

show_date_time()