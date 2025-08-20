#!/usr/bin/env python3
"""
Примеры использования Gmail API Tools
"""

import os
import pandas as pd
from datetime import datetime
from universal_sender import UniversalGmailSender
from smtp_sender import SMTPGmailSender
from auth_utils import check_token_info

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

def example_3_with_attachment():
    """Пример 3: Отправка с вложением"""
    print("\n=== Пример 3: Отправка с вложением ===")
    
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

def example_4_bulk_send():
    """Пример 4: Массовая отправка"""
    print("\n=== Пример 4: Массовая отправка ===")
    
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

def example_5_token_check():
    """Пример 5: Проверка токена"""
    print("\n=== Пример 5: Проверка токена ===")
    
    info = check_token_info()
    if info:
        print("✅ Токен найден и информация получена")
    else:
        print("❌ Токен не найден")
        print("💡 Запустите python auth.py для создания токена")

def main():
    """Запуск примеров"""
    print("🚀 Gmail API Tools - Примеры использования\n")
    
    # Запускаем примеры
    example_1_api_send()
    example_2_smtp_send()
    example_3_with_attachment()
    example_4_bulk_send()
    example_5_token_check()
    
    print("\n✨ Все примеры выполнены!")

if __name__ == "__main__":
    main() 