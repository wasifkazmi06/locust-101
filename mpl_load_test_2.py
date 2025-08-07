import json
import random
import uuid
from CSVReaderPanda import CSVReaderPanda
from locust import SequentialTaskSet, TaskSet, constant_throughput, task, FastHttpUser
from CSVRead import CSVRead
from CSVReader import CSVReader


access_key = "A1UGI1QJ1LKO2W0DLAE3"
device_id = "test_device_id"
platform = "test_platform"
user_ip_address = "test_user_ip_address"
from_date = "2025-06-01T14:20:23.000"
to_date = "2025-06-10T14:20:23.000"
test_data = CSVReader("/Users/wasif_kazmi/Documents/locust/test_data_user.csv").read_data()
test_data_txn = CSVReader("/Users/wasif_kazmi/Documents/locust/test_data_txn.csv").read_data()
amount = "1.23"


# def on_start(self):
#             self.data = random.choice(test_data)
#             self.data_txn = random.choice(test_data_txn)

class get_txn_detail(TaskSet):
    @task
    def get_txn_detail(self):
                data = random.choice(test_data)
                headers = {
                    "Content-Type": "application/json",
                    "accesskey": access_key,
                    "signature": data['userTxnDetailSignature'],
                    "deviceid": device_id,
                    "platform": platform,
                    "useripaddress": user_ip_address,
                }
                params = {
                    "mobile": data['mobile'],
                    "fromDate": from_date,
                    "toDate": to_date
                }

                with self.client.get("/api/mpl/v0/user/transaction-details", name = "User Transaction Details", catch_response = True, params = params, headers = headers) as response:
                        print("Executed for: " + data['mobile'])
                    # if response.status_code == 200:
                    #     assert response.json()[0]["transactionId"] is not None
                    #     print("Get Txn Details Response: " + response.text + "\n" + str(response))
                    #     response.success()
                    # else:
                    #     print("Get Txn Details Response: " + response.text + "\n" + str(response))
                    #     response.failure("Failed")

class txn_enquiry(TaskSet):
    @task
    def txn_enquiry(self):
                data_txn = random.choice(test_data_txn)
                headers = {
                    "Content-Type": "application/json",
                    "accesskey": access_key,
                    "signature": data_txn['enquirySignature'],
                    "deviceid": device_id,
                    "platform": platform,
                    "useripaddress": user_ip_address,
                }
                params = {
                    "merchantTxnId": data_txn['merchantTxnId'],
                }

                with self.client.get("/api/mpl/v0/transaction/enquiry", name = "Transaction Enquiry", catch_response = True, params = params, headers = headers) as response:
                        print("Executed for enquiry: " + data_txn['merchantTxnId'])
                    # if response.status_code == 200:
                    #     assert response.json()["merchantTxnId"] is not None
                    #     print("Txn Enquiry Response: " + response.text + "\n" + str(response))
                    #     response.success()
                    # else:
                    #     print("Txn Enquiry Response: " + response.text + "\n" + str(response))
                    #     response.failure("Failed")

class mpl_load_test(FastHttpUser):
    tasks = {get_txn_detail:2, txn_enquiry:1}