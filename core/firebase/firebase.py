from firebase_admin import credentials, initialize_app, db
import os


dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, 'admin_sdk.json')

cred = credentials.Certificate(filename)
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