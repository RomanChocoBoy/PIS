class Worker:
    def __init__(self):
        self.name = None
        self.salary = None

    def fromStr(self, str):
        data = str.split('"')
        self.name = data[1]
        self.salary = int(data[2])

    def printWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print("----------------------------------------")


class Driver(Worker):
    def __init__(self):
        super().__init__()
        self.car = None

    def fromStr(self, str):
        super().fromStr(str)
        data = str.split('"')
        self.car = data[3]

    def printWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print(f"Машина: {self.car}")
        print("----------------------------------------")


class SpecWorker(Worker):
    def __init__(self):
        super().__init__()
        self.tool = None

    def fromStr(self, str):
        super().fromStr(str)
        data = str.split('"')
        self.tool = data[3]

    def printWorker(self):
        print(f"Имя: {self.name}")
        print(f"Зарплата: {self.salary}")
        print(f"Инструмент: {self.tool}")
        print("----------------------------------------")


class FileReader:
    def readTheFile(self):
        with open("./workers", 'r', encoding='utf-8') as f:
            lines = []
            for line in f.readlines():
                lines.append(line)
        return lines


def manageNewWorker(line):
    worker_type = line.split('"')[0].strip()
    worker = None

    if worker_type == "worker":
        worker = Worker()
    elif worker_type == "driver":
        worker = Driver()
    elif worker_type == "specworker":
        worker = SpecWorker()

    worker.fromStr(line)
    return worker


class WorkerManager:
    def __init__(self):
        self.workers = []

    def setNewWorker(self, worker):
        self.workers.append(worker)

    def showNewWorkers(self):
        for worker in self.workers:
            worker.printWorker()


file_reader = FileReader()
manager = WorkerManager()

lines = file_reader.readTheFile()

for line in lines:
    worker = manageNewWorker(line)
    manager.setNewWorker(worker)

manager.showNewWorkers()
