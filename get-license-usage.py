import os
from pprint import pp
import requests
import json
from datetime import datetime

token = os.getenv("token")

headers = {
    "Content-Type": "application/json; charset=UTF-8",
    "Accept": "application/json; charset=UTF-8",
    "x-redlock-auth": "{}".format(token),
}


def getLicense(acc_id, url):
    payload = json.dumps(
        {
            "accountIds": [acc_id],
            "timeRange": {
                "type": "relative",
                "value": {"unit": "week", "amount": 1},
                "relativeTimeType": "BACKWARD",
            },
            "pageToken": None,
        }
    )

    response_json = requests.request("POST", url, headers=headers, data=payload).json()

    response_json["availableAsOf"] = datetime.fromtimestamp(
        response_json["availableAsOf"] / 1000
    ).strftime("%Y-%m-%d %H:%M:%S")

    for item in response_json["dataPoints"]:
        item["timeRange"]["startTime"] = datetime.fromtimestamp(
            item["timeRange"]["startTime"] / 1000
        ).strftime("%Y-%m-%d %H:%M:%S")

        item["timeRange"]["endTime"] = datetime.fromtimestamp(
            item["timeRange"]["endTime"] / 1000
        ).strftime("%Y-%m-%d %H:%M:%S")
    return response_json


payload = ""
url = "https://api0.prismacloud.io/cloud"
response_json = requests.request("GET", url, headers=headers, data=payload).json()

account_ids = []

for acc in response_json:
    account_ids.append(acc["accountId"])

url = "https://api0.prismacloud.io/license/api/v2/time_series"

for acc in account_ids:
    print("*************************************")
    print(f"Account: {acc}")
    print("*************************************")
    pp(getLicense(acc, url))
