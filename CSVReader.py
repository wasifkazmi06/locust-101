import csv

class CSVReader:
    def __init__(self, filepath):
        self.file_path = filepath

    def read_data(self):
        file = csv.DictReader(open(self.file_path))
        data = []
        for element in file:
            data.append(element)
        return data
