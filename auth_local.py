from google_auth_oauthlib.flow import InstalledAppFlow
from auth_utils import SCOPES, save_credentials
import logging

logging.basicConfig(
	level=logging.INFO,
	format='%(asctime)s [%(levelname)s] %(message)s',
	handlers=[logging.StreamHandler()]
)

def main(credentials_file='credentials.json', token_file='token.json'):
	print("🖥️ Локальная авторизация (run_local_server)")
	flow = InstalledAppFlow.from_client_secrets_file(credentials_file, SCOPES)
	creds = flow.run_local_server(port=0, prompt='consent', access_type='offline')
	save_credentials(creds, token_file)
	print("✅ Готово. Токен сохранен и auto-refresh включен")

if __name__ == '__main__':
	main() 