from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

SCOPES = ['https://www.googleapis.com/auth/gmail.send']

def main():
    # Указываем redirect_uri вручную
    flow = InstalledAppFlow.from_client_secrets_file(
        'credentials.json',
        SCOPES,
        redirect_uri='urn:ietf:wg:oauth:2.0:oob'
    )

    auth_url, _ = flow.authorization_url(prompt='consent')
    print(f"\n🔗 Перейди по ссылке в браузере и авторизуйся:\n{auth_url}")
    
    # Вставляем код авторизации вручную
    code = input("\n🔑 Вставь код авторизации сюда: ")
    flow.fetch_token(code=code)
    creds = flow.credentials

    # Сохраняем токен
    with open('token.json', 'w') as token_file:
        token_file.write(creds.to_json())

    print("\n✅ Авторизация успешна. Файл token.json сохранён.")

if __name__ == '__main__':
    main()
