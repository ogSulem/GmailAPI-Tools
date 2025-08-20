import os
import logging
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
import base64
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

class UniversalGmailSender:
    """Универсальный отправитель писем через Gmail"""
    
    def __init__(self, method='api', **kwargs):
        """
        Инициализация отправителя
        
        Args:
            method (str): Метод отправки ('api' или 'smtp')
            **kwargs: Дополнительные параметры для SMTP
        """
        self.method = method.lower()
        self.kwargs = kwargs
        
        # Настройка логирования
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[logging.StreamHandler()]
        )
        
        if self.method == 'smtp':
            self._init_smtp()
        elif self.method == 'api':
            self._init_api()
        else:
            raise ValueError("Метод должен быть 'api' или 'smtp'")
    
    def _init_smtp(self):
        """Инициализация SMTP"""
        try:
            import smtplib
            self.smtp_server = self.kwargs.get('smtp_server', 'smtp.gmail.com')
            self.smtp_port = self.kwargs.get('smtp_port', 587)
            self.email = self.kwargs.get('email')
            self.password = self.kwargs.get('password')
            
            if not self.email or not self.password:
                raise ValueError("Для SMTP метода нужны email и password")
                
            logging.info(f"✅ SMTP инициализирован: {self.email}")
            
        except ImportError:
            raise ImportError("Для SMTP метода нужен модуль smtplib")
    
    def _init_api(self):
        """Инициализация API с автоматическим обновлением токенов"""
        from auth_utils import get_valid_credentials
        
        token_file = self.kwargs.get('token_file', 'token.json')
        credentials_file = self.kwargs.get('credentials_file', 'credentials.json')
        
        try:
            # Используем улучшенную функцию аутентификации
            self.creds = get_valid_credentials(credentials_file, token_file)
            
            if not self.creds or not self.creds.valid:
                raise Exception("Не удалось получить валидные credentials")
            
            self.service = build('gmail', 'v1', credentials=self.creds)
            logging.info("✅ Gmail API инициализирован")
            
        except Exception as e:
            logging.error(f"❌ Ошибка инициализации API: {str(e)}")
            logging.info("💡 Запустите python auth.py для создания нового токена")
            raise Exception(f"Ошибка инициализации API: {str(e)}")
    
    def send_email(self, to_email, subject, body, attachment_path=None):
        """
        Отправка письма
        
        Args:
            to_email (str): Email получателя
            subject (str): Тема письма
            body (str): Текст письма
            attachment_path (str, optional): Путь к файлу для вложения
        """
        if self.method == 'api':
            return self._send_via_api(to_email, subject, body, attachment_path)
        elif self.method == 'smtp':
            return self._send_via_smtp(to_email, subject, body, attachment_path)
    
    def _send_via_api(self, to_email, subject, body, attachment_path=None):
        """Отправка через Gmail API"""
        try:
            msg = MIMEMultipart()
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # Добавляем вложение если указано
            if attachment_path and os.path.exists(attachment_path):
                with open(attachment_path, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    
                    filename = os.path.basename(attachment_path)
                    part.add_header(
                        'Content-Disposition',
                        'attachment',
                        filename=('utf-8', '', filename)
                    )
                    msg.attach(part)
                logging.info(f"📎 Вложение добавлено: {attachment_path}")
            
            raw_msg = base64.urlsafe_b64encode(msg.as_bytes()).decode()
            self.service.users().messages().send(userId='me', body={'raw': raw_msg}).execute()
            
            logging.info(f"✅ Письмо отправлено через API на {to_email}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Ошибка отправки через API: {str(e)}")
            return False
    
    def _send_via_smtp(self, to_email, subject, body, attachment_path=None):
        """Отправка через SMTP"""
        try:
            import smtplib
            
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # Добавляем вложение если указано
            if attachment_path and os.path.exists(attachment_path):
                with open(attachment_path, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    
                    filename = os.path.basename(attachment_path)
                    part.add_header(
                        'Content-Disposition',
                        'attachment',
                        filename=('utf-8', '', filename)
                    )
                    msg.attach(part)
                logging.info(f"📎 Вложение добавлено: {attachment_path}")
            
            # Подключаемся к SMTP серверу
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            
            # Отправляем письмо
            text = msg.as_string()
            server.sendmail(self.email, to_email, text)
            server.quit()
            
            logging.info(f"✅ Письмо отправлено через SMTP на {to_email}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Ошибка отправки через SMTP: {str(e)}")
            return False
    
    def send_bulk_emails(self, recipients, subject, body, attachment_path=None):
        """
        Массовая отправка писем
        
        Args:
            recipients (list): Список email адресов
            subject (str): Тема письма
            body (str): Текст письма
            attachment_path (str, optional): Путь к файлу для вложения
        """
        success_count = 0
        total_count = len(recipients)
        
        logging.info(f"📧 Начинаю массовую отправку на {total_count} адресов через {self.method.upper()}...")
        
        for i, recipient in enumerate(recipients, 1):
            logging.info(f"Отправка {i}/{total_count}: {recipient}")
            
            if self.send_email(recipient, subject, body, attachment_path):
                success_count += 1
            
            # Небольшая пауза между отправками
            import time
            time.sleep(1)
        
        logging.info(f"📊 Массовая отправка завершена: {success_count}/{total_count} успешно")
        return success_count, total_count

def main():
    """Пример использования универсального отправителя"""
    
    # Пример с API методом
    print("=== Тест API метода ===")
    try:
        sender_api = UniversalGmailSender('api', token_file='token.json')
        success = sender_api.send_email(
            'test@example.com',
            f"Тест API {datetime.now().strftime('%d.%m.%Y %H:%M')}",
            "Это тестовое письмо отправлено через Gmail API"
        )
        print("✅ API тест завершен" if success else "❌ API тест провален")
    except Exception as e:
        print(f"❌ Ошибка API: {e}")
    
    # Пример с SMTP методом
    print("\n=== Тест SMTP метода ===")
    try:
        sender_smtp = UniversalGmailSender('smtp', 
            email='your_email@gmail.com',
            password='your_app_password'
        )
        success = sender_smtp.send_email(
            'test@example.com',
            f"Тест SMTP {datetime.now().strftime('%d.%m.%Y %H:%M')}",
            "Это тестовое письмо отправлено через SMTP"
        )
        print("✅ SMTP тест завершен" if success else "❌ SMTP тест провален")
    except Exception as e:
        print(f"❌ Ошибка SMTP: {e}")

if __name__ == "__main__":
    main() 