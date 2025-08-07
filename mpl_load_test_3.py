import pytest, random
from playwright.async_api import *
from CSVReader import CSVReader
from locust import FastHttpUser, task

access_key = "A1UGI1QJ1LKO2W0DLAE3"
device_id = "test_device_id"
platform = "test_platform"
user_ip_address = "test_user_ip_address"
from_date = "2025-06-01T14:20:23.000"
to_date = "2025-06-10T14:20:23.000"
amount = "1.23"
data_user = CSVReader("/Users/wasif_kazmi/Documents/locust/test_data_user.csv").read_data()
data_txn = CSVReader("/Users/wasif_kazmi/Documents/locust/test_data_txn.csv").read_data()

@pytest.fixture(autouse=True, scope="session")
def api_context(playwright: Playwright) -> APIRequestContext: # type: ignore
    api_context = playwright.request.new_context(
        base_url="https://sboxapi.lazypay.in",
        extra_http_headers = {
            "Content-Type": "application/json",
            "accesskey": access_key,
            "deviceid": device_id,
            "platform": platform,
            "useripaddress": user_ip_address,
        },
    )
    yield api_context
    api_context.dispose()

@task
def get_txn_detail(api_context: APIRequestContext):
    data = random.choice(data_user)
    response = api_context.get(
        "/api/mpl/v0/user/transaction-details",
       headers = {
                    "signature": data['userTxnDetailSignature'],
                },
        params = {
                    "mobile": data['mobile'],
                    "fromDate": from_date,
                    "toDate": to_date
                }
        )
    
    if response.status_code == 200:
        assert response.json()[0]["transactionId"] is not None
        print("Get Txn Details Response: " + response.text + "\n" + str(response))
        response.success()
    else:
        print("Get Txn Details Response: " + response.text + "\n" + str(response))
        response.failure("Failed")

class mpl_load_test(FastHttpUser):
    tasks = {get_txn_detail}