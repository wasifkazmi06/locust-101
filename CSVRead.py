import csv, random

data = []

class CSVRead:
    def __init__(self, file):
        try:
            file = open(file)
        except:
            print("File not found!")    

        self.file = file
        self.reader = csv.DictReader(file)


    def read(self):
        return random.choice(list(self.reader))
