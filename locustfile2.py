from locust import task
from CSVReader import CSVReader
import requests
import random

@task
def call_api():
    test_data = CSVReader("/Users/wasif_kazmi/Documents/locust/CSVReader").read_data
    print(test_data)
    url = "http://risk-sbox.lazypay.net/RiskAPI/risk/v0/tentative-product-limit-post-mitc"
    params = {
        "mobile": random.choice(test_data)['mobile'],
        "products": "BNPL",
        "tenant": "MEESHO",
        "merchantId": "123",
        "mitcYearValidity": "5"
    }
    headers = {
        "Content-Type": "application/json"
    }

    response = requests.get(url, params=params, headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")

if __name__ == "__main__":
    call_api()