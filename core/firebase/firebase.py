from firebase_admin import credentials, initialize_app, db
from decouple import config
import os
import json

service_account_json = config("GOOGLE_APPLICATION_CREDENTIALS_JSON", default=None)

if not service_account_json:
    raise RuntimeError("GOOGLE_APPLICATION_CREDENTIALS_JSON not set or empty")

service_account_info = json.loads(service_account_json)

cred = credentials.Certificate(service_account_info)
initialize_app(
    cred, {"databaseURL": "https://niya-web-default-rtdb.asia-southeast1.firebasedatabase.app"}
)


def getHistoryFromDatabase(uid):
    ref = db.reference(f"/root/chat_history/{uid}")
    data = ref.get()
    if (data is None):
        return None

    return (data["history"])

def setHistoryInDatabase(uid, history):
    ref = db.reference(f'root/chat_history/{uid}')
    ref.update({ "history": str(history) })