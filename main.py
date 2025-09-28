class Worker:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def PrintWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print("----------------------------------------")


class Driver(Worker):
    def __init__(self, name, salary, car):
        super().__init__(name, salary)
        self.car = car

    def PrintWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print(f"Машина: {self.car}")
        print("----------------------------------------")


class SpecWorker(Worker):
    def __init__(self, name, salary, tool):
        super().__init__(name, salary)
        self.tool = tool

    def PrintWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print(f"Инструмент: {self.tool}")
        print("----------------------------------------")


class Manager:
    def __init__(self):
        self.workers = []

    def ManageNewWorkers(self):
        with open("./workers", 'r', encoding='utf-8') as f:
            for line in f.readlines():
                data = line.split('"')
                name = data[1].strip()
                salary = int(data[2].strip())
                worker_type = data[0].strip()

                if worker_type == "worker":
                    worker = Worker(name,salary)
                elif worker_type == "driver":
                    car = data[3]
                    worker = Driver(name, salary, car)
                else:
                    tool = data[3]
                    worker = SpecWorker(name, salary, tool)
                self.workers.append(worker)

    def ShowNewWorkers(self):
        for worker in self.workers:
            worker.PrintWorker()



Manager1 = Manager()
Manager1.ManageNewWorkers()
Manager1.ShowNewWorkers()
