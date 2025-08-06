#!/usr/bin/env python3
"""
Примеры использования Gmail API Tools
"""

import os
import pandas as pd
from datetime import datetime
from universal_sender import UniversalGmailSender
from smtp_sender import SMTPGmailSender
from offline_auth import OfflineGmailAuth

def example_1_api_send():
    """Пример 1: Отправка через Gmail API"""
    print("=== Пример 1: Отправка через Gmail API ===")
    
    try:
        sender = UniversalGmailSender('api', token_file='token.json')
        
        success = sender.send_email(
            'test@example.com',
            f'Тест API {datetime.now().strftime("%d.%m.%Y %H:%M")}',
            'Это тестовое письмо отправлено через Gmail API.\n\nС уважением,\nGmail API Tools'
        )
        
        if success:
            print("✅ Письмо отправлено через API")
        else:
            print("❌ Ошибка отправки через API")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def example_2_smtp_send():
    """Пример 2: Отправка через SMTP"""
    print("\n=== Пример 2: Отправка через SMTP ===")
    
    # Замените на свои данные
    EMAIL = "your_email@gmail.com"
    PASSWORD = "your_app_password"
    
    try:
        sender = SMTPGmailSender(EMAIL, PASSWORD)
        
        success = sender.send_email(
            'test@example.com',
            f'Тест SMTP {datetime.now().strftime("%d.%m.%Y %H:%M")}',
            'Это тестовое письмо отправлено через SMTP.\n\nС уважением,\nGmail API Tools'
        )
        
        if success:
            print("✅ Письмо отправлено через SMTP")
        else:
            print("❌ Ошибка отправки через SMTP")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def example_3_bulk_send():
    """Пример 3: Массовая отправка"""
    print("\n=== Пример 3: Массовая отправка ===")
    
    recipients = [
        'user1@example.com',
        'user2@example.com',
        'user3@example.com'
    ]
    
    try:
        sender = UniversalGmailSender('api', token_file='token.json')
        
        success_count, total_count = sender.send_bulk_emails(
            recipients,
            'Массовая рассылка',
            'Это тестовое письмо массовой рассылки.\n\nС уважением,\nGmail API Tools'
        )
        
        print(f"📊 Отправлено: {success_count}/{total_count}")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def example_4_with_attachment():
    """Пример 4: Отправка с вложением"""
    print("\n=== Пример 4: Отправка с вложением ===")
    
    # Создаем тестовый Excel файл
    data = {
        'Имя': ['Иван', 'Мария', 'Петр'],
        'Возраст': [25, 30, 35],
        'Город': ['Москва', 'СПб', 'Казань']
    }
    df = pd.DataFrame(data)
    excel_file = f'test_report_{datetime.now().strftime("%Y%m%d")}.xlsx'
    df.to_excel(excel_file, index=False)
    
    try:
        sender = UniversalGmailSender('api', token_file='token.json')
        
        success = sender.send_email(
            'test@example.com',
            f'Отчет {datetime.now().strftime("%d.%m.%Y")}',
            'Отчет во вложении.\n\nС уважением,\nGmail API Tools',
            attachment_path=excel_file
        )
        
        if success:
            print("✅ Письмо с вложением отправлено")
            # Удаляем временный файл
            os.remove(excel_file)
        else:
            print("❌ Ошибка отправки с вложением")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def example_5_token_management():
    """Пример 5: Управление токенами"""
    print("\n=== Пример 5: Управление токенами ===")
    
    auth = OfflineGmailAuth()
    
    # Проверяем токен
    if auth.check_token_validity():
        print("✅ Токен валиден")
        
        # Получаем информацию
        info = auth.get_token_info()
        if info:
            print(f"📧 Email: {info['email']}")
            print(f"📬 Всего писем: {info['messages_total']}")
            print(f"🧵 Всего тем: {info['threads_total']}")
            print(f"⏰ Истекает: {info['expires_at']}")
        
        # Создаем резервную копию
        if auth.backup_token():
            print("✅ Резервная копия создана")
        
    else:
        print("❌ Токен невалиден")
        print("💡 Запустите auth.py для создания нового токена")

def example_6_compare_methods():
    """Пример 6: Сравнение методов отправки"""
    print("\n=== Пример 6: Сравнение методов отправки ===")
    
    test_email = 'test@example.com'
    subject = f'Сравнение методов {datetime.now().strftime("%H:%M")}'
    body = 'Это тестовое письмо для сравнения методов отправки.'
    
    # API метод
    print("📧 Тестирую API метод...")
    try:
        sender_api = UniversalGmailSender('api', token_file='token.json')
        api_success = sender_api.send_email(test_email, subject, body)
        print(f"API результат: {'✅' if api_success else '❌'}")
    except Exception as e:
        print(f"API ошибка: {e}")
    
    # SMTP метод
    print("📧 Тестирую SMTP метод...")
    try:
        sender_smtp = UniversalGmailSender('smtp', 
            email='your_email@gmail.com',
            password='your_app_password'
        )
        smtp_success = sender_smtp.send_email(test_email, subject, body)
        print(f"SMTP результат: {'✅' if smtp_success else '❌'}")
    except Exception as e:
        print(f"SMTP ошибка: {e}")

def example_7_error_handling():
    """Пример 7: Обработка ошибок"""
    print("\n=== Пример 7: Обработка ошибок ===")
    
    # Тест с несуществующим токеном
    print("🔍 Тест с несуществующим токеном...")
    try:
        sender = UniversalGmailSender('api', token_file='nonexistent.json')
    except FileNotFoundError as e:
        print(f"✅ Правильно обработана ошибка: {e}")
    
    # Тест с неверными SMTP данными
    print("🔍 Тест с неверными SMTP данными...")
    try:
        sender = UniversalGmailSender('smtp', 
            email='invalid@email.com',
            password='wrong_password'
        )
    except ValueError as e:
        print(f"✅ Правильно обработана ошибка: {e}")

def main():
    """Запуск всех примеров"""
    print("🚀 Gmail API Tools - Примеры использования\n")
    
    # Запускаем примеры
    example_1_api_send()
    example_2_smtp_send()
    example_3_bulk_send()
    example_4_with_attachment()
    example_5_token_management()
    example_6_compare_methods()
    example_7_error_handling()
    
    print("\n✨ Все примеры выполнены!")

if __name__ == "__main__":
    main() 