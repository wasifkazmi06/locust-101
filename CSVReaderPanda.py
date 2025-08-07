import random
import pandas as pd
from locust import HttpUser, task

class CSVReaderPanda():
    def __init__(self, filepath):
        self.file_path = filepath

    def read(self):
        data = pd.read_csv(self.file_path)
        return data

# class printit(HttpUser):

#     @task
#     def printit():
#         data = CSVReaderPanda("/Users/wasif_kazmi/Documents/locust/TestDate.csv")
#         print(data)

