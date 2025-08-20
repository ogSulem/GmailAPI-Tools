from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
import os
import json
import logging

logging.basicConfig(
	level=logging.INFO,
	format='%(asctime)s [%(levelname)s] %(message)s',
	handlers=[logging.StreamHandler()]
)

SCOPES = ['https://www.googleapis.com/auth/gmail.send']


def save_credentials(creds, token_file='token.json'):
	with open(token_file, 'w') as token:
		token.write(creds.to_json())
	logging.info(f"💾 Токен сохранен в {token_file}")


def get_valid_credentials(credentials_file='credentials.json', token_file='token.json'):
	"""Загружает токен и при необходимости автоматически обновляет его."""
	creds = None
	if os.path.exists(token_file):
		try:
			creds = Credentials.from_authorized_user_file(token_file, SCOPES)
			logging.info("✅ Токен загружен из файла")
		except Exception as e:
			logging.error(f"❌ Ошибка загрузки токена: {e}")
			creds = None

	if creds:
		if creds.expired and creds.refresh_token:
			try:
				logging.info("🔄 Токен истек, обновляю...")
				creds.refresh(Request())
				save_credentials(creds, token_file)
				return creds
			except Exception as e:
				logging.error(f"❌ Ошибка обновления токена: {e}")
				creds = None
		elif creds.expired and not creds.refresh_token:
			logging.warning("⚠️ Токен истек и отсутствует refresh_token. Нужна новая авторизация.")
			creds = None
		else:
			logging.info("✅ Токен валиден")
			return creds

	# Если сюда дошли — нужен новый токен. Создают через auth_local.py или auth_remote.py
	raise FileNotFoundError("Требуется первичная авторизация. Запустите auth_local.py или auth_remote.py.")


def check_token_info(token_file='token.json'):
	"""Возвращает информацию о токене для диагностики."""
	if not os.path.exists(token_file):
		logging.warning("⚠️ Файл токена не найден")
		return None
	try:
		with open(token_file, 'r') as f:
			token_data = json.load(f)
		info = {
			'has_refresh_token': 'refresh_token' in token_data,
			'token_file_exists': True,
			'scopes': token_data.get('scopes', []),
			'expiry': token_data.get('expiry')
		}
		logging.info("📋 Информация о токене загружена")
		return info
	except Exception as e:
		logging.error(f"❌ Ошибка чтения токена: {e}")
		return None 