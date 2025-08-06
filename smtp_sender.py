import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
import os
import logging
from datetime import datetime

class SMTPGmailSender:
    """Класс для отправки писем через SMTP Gmail"""
    
    def __init__(self, email, password, smtp_server="smtp.gmail.com", smtp_port=587):
        """
        Инициализация SMTP отправителя
        
        Args:
            email (str): Email адрес
            password (str): Пароль приложения Gmail
            smtp_server (str): SMTP сервер (по умолчанию Gmail)
            smtp_port (int): Порт SMTP (по умолчанию 587)
        """
        self.email = email
        self.password = password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        
        # Настройка логирования
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[logging.StreamHandler()]
        )
    
    def send_email(self, to_email, subject, body, attachment_path=None):
        """
        Отправка письма через SMTP
        
        Args:
            to_email (str): Email получателя
            subject (str): Тема письма
            body (str): Текст письма
            attachment_path (str, optional): Путь к файлу для вложения
        """
        try:
            # Создаем сообщение
            msg = MIMEMultipart()
            msg['From'] = self.email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Добавляем текст письма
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
                logging.info(f"Вложение добавлено: {attachment_path}")
            
            # Подключаемся к SMTP серверу
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            
            # Отправляем письмо
            text = msg.as_string()
            server.sendmail(self.email, to_email, text)
            server.quit()
            
            logging.info(f"✅ Письмо успешно отправлено на {to_email}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Ошибка отправки письма: {str(e)}")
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
        
        logging.info(f"📧 Начинаю массовую отправку на {total_count} адресов...")
        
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
    """Пример использования SMTP отправителя"""
    
    # Настройки (замените на свои)
    EMAIL = "your_email@gmail.com"
    PASSWORD = "your_app_password"  # Пароль приложения Gmail
    TO_EMAIL = "recipient@example.com"
    
    # Создаем отправителя
    sender = SMTPGmailSender(EMAIL, PASSWORD)
    
    # Отправляем тестовое письмо
    subject = f"Тестовое письмо {datetime.now().strftime('%d.%m.%Y %H:%M')}"
    body = "Это тестовое письмо отправлено через SMTP Gmail API Tools."
    
    success = sender.send_email(TO_EMAIL, subject, body)
    
    if success:
        print("✅ Тестовое письмо отправлено успешно!")
    else:
        print("❌ Ошибка отправки письма")

if __name__ == "__main__":
    main() 