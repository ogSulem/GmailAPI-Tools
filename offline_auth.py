import json
import os
import logging
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

class OfflineGmailAuth:
    """Класс для работы с Gmail API в офлайн режиме"""
    
    def __init__(self, token_file='token.json', credentials_file='credentials.json'):
        """
        Инициализация офлайн аутентификации
        
        Args:
            token_file (str): Путь к файлу с токеном
            credentials_file (str): Путь к файлу с credentials
        """
        self.token_file = token_file
        self.credentials_file = credentials_file
        
        # Настройка логирования
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[logging.StreamHandler()]
        )
    
    def load_credentials(self):
        """Загружает сохраненные credentials"""
        try:
            if os.path.exists(self.token_file):
                creds = Credentials.from_authorized_user_file(self.token_file, 
                    ['https://www.googleapis.com/auth/gmail.send'])
                
                # Проверяем, не истек ли токен
                if creds and creds.expired and creds.refresh_token:
                    logging.info("🔄 Обновляю истекший токен...")
                    creds.refresh(Request())
                    
                    # Сохраняем обновленный токен
                    with open(self.token_file, 'w') as token:
                        token.write(creds.to_json())
                    logging.info("✅ Токен обновлен и сохранен")
                
                return creds
            else:
                logging.error(f"❌ Файл токена не найден: {self.token_file}")
                return None
                
        except Exception as e:
            logging.error(f"❌ Ошибка загрузки credentials: {str(e)}")
            return None
    
    def check_token_validity(self):
        """Проверяет валидность токена"""
        creds = self.load_credentials()
        if not creds:
            return False
        
        try:
            # Пытаемся создать сервис для проверки
            service = build('gmail', 'v1', credentials=creds)
            # Простая проверка - получаем профиль пользователя
            profile = service.users().getProfile(userId='me').execute()
            logging.info(f"✅ Токен валиден. Email: {profile.get('emailAddress')}")
            return True
        except Exception as e:
            logging.error(f"❌ Токен невалиден: {str(e)}")
            return False
    
    def get_token_info(self):
        """Получает информацию о токене"""
        creds = self.load_credentials()
        if not creds:
            return None
        
        try:
            service = build('gmail', 'v1', credentials=creds)
            profile = service.users().getProfile(userId='me').execute()
            
            token_info = {
                'email': profile.get('emailAddress'),
                'messages_total': profile.get('messagesTotal'),
                'threads_total': profile.get('threadsTotal'),
                'expires_at': creds.expiry.isoformat() if creds.expiry else None,
                'scopes': creds.scopes
            }
            
            return token_info
        except Exception as e:
            logging.error(f"❌ Ошибка получения информации о токене: {str(e)}")
            return None
    
    def create_service(self):
        """Создает Gmail сервис для работы с API"""
        creds = self.load_credentials()
        if not creds:
            return None
        
        try:
            service = build('gmail', 'v1', credentials=creds)
            logging.info("✅ Gmail сервис создан успешно")
            return service
        except Exception as e:
            logging.error(f"❌ Ошибка создания сервиса: {str(e)}")
            return None
    
    def backup_token(self, backup_path=None):
        """Создает резервную копию токена"""
        if not os.path.exists(self.token_file):
            logging.error("❌ Файл токена не найден для резервного копирования")
            return False
        
        if not backup_path:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_path = f"token_backup_{timestamp}.json"
        
        try:
            import shutil
            shutil.copy2(self.token_file, backup_path)
            logging.info(f"✅ Резервная копия создана: {backup_path}")
            return True
        except Exception as e:
            logging.error(f"❌ Ошибка создания резервной копии: {str(e)}")
            return False
    
    def restore_token(self, backup_path):
        """Восстанавливает токен из резервной копии"""
        if not os.path.exists(backup_path):
            logging.error(f"❌ Файл резервной копии не найден: {backup_path}")
            return False
        
        try:
            import shutil
            shutil.copy2(backup_path, self.token_file)
            logging.info(f"✅ Токен восстановлен из: {backup_path}")
            return True
        except Exception as e:
            logging.error(f"❌ Ошибка восстановления токена: {str(e)}")
            return False

def main():
    """Пример использования офлайн аутентификации"""
    
    auth = OfflineGmailAuth()
    
    print("🔍 Проверка токена...")
    if auth.check_token_validity():
        print("✅ Токен валиден!")
        
        # Получаем информацию о токене
        token_info = auth.get_token_info()
        if token_info:
            print(f"📧 Email: {token_info['email']}")
            print(f"📬 Всего писем: {token_info['messages_total']}")
            print(f"🧵 Всего тем: {token_info['threads_total']}")
            print(f"⏰ Истекает: {token_info['expires_at']}")
        
        # Создаем резервную копию
        auth.backup_token()
        
    else:
        print("❌ Токен невалиден или отсутствует")
        print("💡 Запустите auth.py для создания нового токена")

if __name__ == "__main__":
    main() 