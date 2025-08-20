from google_auth_oauthlib.flow import InstalledAppFlow
from auth_utils import SCOPES, save_credentials
import logging

logging.basicConfig(
	level=logging.INFO,
	format='%(asctime)s [%(levelname)s] %(message)s',
	handlers=[logging.StreamHandler()]
)

def main(credentials_file='credentials.json', token_file='token.json'):
	print("🌐 Удаленная авторизация (ссылка + код)")
	flow = InstalledAppFlow.from_client_secrets_file(
		credentials_file,
		SCOPES,
		redirect_uri='urn:ietf:wg:oauth:2.0:oob'
	)
	auth_url, _ = flow.authorization_url(
		prompt='consent',
		access_type='offline',
		include_granted_scopes='true'
	)
	print(f"\n🔗 Перейдите по ссылке и авторизуйтесь:\n{auth_url}\n")
	code = input("🔑 Вставьте код авторизации: ").strip()
	flow.fetch_token(code=code)
	creds = flow.credentials
	save_credentials(creds, token_file)
	print("✅ Готово. Токен сохранен и auto-refresh включен")

if __name__ == '__main__':
	main() 