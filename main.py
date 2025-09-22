from datetime import datetime
from idlelib.iomenu import encoding


class Building:
    def __init__(self, owner, date_string, price):
        self.owner = owner
        self.date = datetime.strptime(date_string, '%Y.%m.%d')
        self.price = price

    def showallinfo(self):
        print(f"Владелец: {self.owner}")
        print(f"Дата постановки на учет: {self.date.strftime('%Y.%m.%d')}")
        print(f"Ориентировочная стоимость: {self.price} руб.")
        print("----------------------------------------")

class Worker:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def PrintWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print("----------------------------------------")

class Manager:
    def ManageNewBuildings(self):
        with open("./Buildings_info", 'r', encoding='utf-8') as f:
            for line in f.readlines():
                data = line.split('"')
                name = data[1]
                data2 = data[2].split()
                date = data2[0]
                price = data2[1]
                home = Building(name, date, price)
                home.showallinfo()


    def ManageNewWorkers(self):
        num1 = int(input("Введите первое число: "))
        num2 = int(input("Введите второе число: "))
        workers = []
        with open("./workers", 'r', encoding='utf-8') as f:
            for line in f.readlines():
                data = line.split('"')
                name = data[1]
                salary = int(data[2])
                if (salary >= num1) and (salary <= num2):
                    worker1 = Worker(name, salary)
                    workers.append(worker1)
        workers.sort(key= lambda x : x.salary)
        for i in workers:
            i.PrintWorker()





Manager1 = Manager()
# Manager1.ManageNewBuildings()
Manager1.ManageNewWorkers()
