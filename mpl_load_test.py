import json
import random
import uuid
from locust import TaskSet, constant_throughput, task, FastHttpUser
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


class get_txn_detail(TaskSet):
    wait_time = constant_throughput(1)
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
                    if response.status_code == 200:
                        assert response.json()[0]["transactionId"] is not None
                        print("Get Txn Details Response: " + response.text + "\n" + str(response))
                        response.success()
                    else:
                        print("Get Txn Details Response: " + response.text + "\n" + str(response))
                        response.failure("Failed")

class txn_enquiry(TaskSet):
    wait_time = constant_throughput(2)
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
                    if response.status_code == 200:
                        assert response.json()["merchantTxnId"] is not None
                        print("Txn Enquiry Response: " + response.text + "\n" + str(response))
                        response.success()
                    else:
                        print("Txn Enquiry Response: " + response.text + "\n" + str(response))
                        response.failure("Failed")

""" class get_account_details(TaskSet):
    wait_time = constant_throughput(3)
    @task
    def get_account_detail(self):
            data = random.choice(test_data)
            headers = {
                "Content-Type": "application/json",
                "accesskey": access_key,
                "signature": data['accountDetailSignature'],
                "deviceid": device_id,
                "platform": platform,
                "useripaddress": user_ip_address,
            }
            params = {
                "mobile": data['mobile'],
            }

            with self.client.get("/api/mpl/v0/user/account-details", name = "Account Details", catch_response = True, params = params, headers = headers) as response:
                if response.status_code == 200:
                    response.json()["accountStatus"] is not None
                    print("Account Details Response: " + response.text + "\n" + str(response))
                    response.success()
                else:
                    print("Account Details Response: " + response.text + "\n" + str(response))
                    response.failure("Failed")  """    

class eligibility(TaskSet):
    wait_time = constant_throughput(5)
    @task
    def eligibility(self):
            data = random.choice(test_data)
            headers = {
                "Content-Type": "application/json",
                "accesskey": access_key,
                "signature": data['eligibilitySignature'],
                "deviceid": device_id,
                "platform": platform,
                "useripaddress": user_ip_address,
            }
            pay_load = {
                "userDetails": {
                     "mobile": data['mobile'],
                     "email": ""
                },
                "amount": {
                     "value": amount,
                     "currency": "INR"
                },
                "address": {
                    "street1": "TEST_STREET_1",
                    "street2": "TEST_STREET_2",
                    "city": "TEST_CITY",
                    "state": "TEST_STATE",
                    "country": "TEST_COUNTRY",
                    "zip": "411045",
                    "landmark": "TEST_LANDMARK",
                    "residenceType": "RENTED"
                },
                "customParams": {
                    "custParam_1": "custParam_1",
                    "custParam_2": "custParam_2"
                }
            }
            json_payload = json.dumps(pay_load)
            print("Eligibility Request: " + json_payload)

            with self.client.post("/api/mpl/v0/transaction/eligibility", name = "Eligibility", catch_response = True, data = json_payload, headers = headers) as response:
                if response.status_code == 200:
                    assert response.json()["txnEligibility"]
                    print("Eligibility Response: " + response.text + "\n" + str(response))
                    response.success()
                else:
                    print("Eligibility Response: " + response.text + "\n" + str(response))
                    response.failure("Failed")

class txn_auth(TaskSet): 
    wait_time = constant_throughput(1)                   
    @task
    def txn_auth(self):
            data = random.choice(test_data)
            mtx = str(uuid.uuid4())
            signature = ""
            headers_signature = {
                "Content-Type": "application/json",
                "accesskey": access_key,
                "data": "merchantAccessKey="+access_key+"&transactionId="+mtx+"&amount="+amount,
            }

            with self.client.post("/temp/getSignature", name = "Signature", catch_response = True, headers = headers_signature) as response:
                            if response.status_code == 200:
                                print("Txn Auth Signature Response: " + response.text + "\n" + str(response))
                                signature = response.text
                                response.success()
                            else:
                                print("Txn Auth Signature Response: " + response.text + "\n" + str(response))
                                response.failure("Failed")

            headers = {
                "Content-Type": "application/json",
                "accesskey": access_key,
                "signature": signature,
                "deviceid": device_id,
                "platform": platform,
                "useripaddress": user_ip_address,
            }
            pay_load = {
                "userDetails": {
                     "mobile": data['mobile'],
                     "email": ""
                },
                "amount": {
                     "value": amount,
                     "currency": "INR"
                },
                "merchantTxnId": mtx,
                "address": {
                    "street1": "TEST_STREET_1",
                    "street2": "TEST_STREET_2",
                    "city": "TEST_CITY",
                    "state": "TEST_STATE",
                    "country": "TEST_COUNTRY",
                    "zip": "411045",
                    "landmark": "TEST_LANDMARK",
                    "residenceType": "RENTED"
                },
                "customParams": {
                    "custParam_1": "custParam_1",
                    "custParam_2": "custParam_2"
                }
            }
            json_payload = json.dumps(pay_load)
            print("Txn Auth Request: " + json_payload)

            with self.client.post("/api/mpl/v0/transaction/authorisation", name = "Transaction Authorisation", catch_response = True, data = json_payload, headers = headers) as response:
                if response.status_code == 200:
                    assert response.json()["status"] == "AUTHORISED"
                    print("Txn Auth Response: " + response.text + "\n" + str(response))
                    response.success()
                else:
                    print("Txn Auth Response: " + response.text + "\n" + str(response))
                    response.failure("Failed")

class mpl_load_test(FastHttpUser):
    # tasks = {get_txn_detail:1, txn_enquiry:1, get_account_details:1, eligibility:1, txn_auth:1}
    tasks = {get_txn_detail:1, txn_enquiry:1, eligibility:1, txn_auth:1}