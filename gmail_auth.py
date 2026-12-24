from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

scopes = ['https://www.googleapis.com/auth/gmail.readonly']

BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE_DIR / 'credentials.json'


def get_credentials():

    if not CREDENTIALS_FILE.exists():
        raise FileNotFoundError(
        "credentials.json was not found in the project folder"
        )
    credentials = None

    if Token_FILE.exists():
        credentials = credentials.from_authorized_user_file(
            str(Token_FILE), scopes
        )

    if credentials and credentials.valid:
        return credentials
    
    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    else :
        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE), scopes
        )
        credentials = flow.run_local_server(port=0)

    TOKEN_FILE.write_text (credentials.to_json(), encoding = "utf-8" )  
    return credentials