import firebase_admin
from firebase_admin import credentials, firestore

from config import settings

_app = None


def init_firebase():
    global _app
    if not settings.FIREBASE_CREDENTIALS_PATH:
        return
    cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
    _app = firebase_admin.initialize_app(cred)
    return _app


def get_firestore():
    if not firebase_admin._apps:
        return None
    return firestore.client()
