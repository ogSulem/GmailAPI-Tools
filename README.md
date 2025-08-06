# Gmail API Tools 🚀

Полноценный инструмент для работы с Gmail API с поддержкой различных методов аутентификации и отправки писем.

## 📋 Возможности

- ✅ **Онлайн аутентификация** через OAuth 2.0
- ✅ **Офлайн аутентификация** с проверкой токенов
- ✅ **SMTP отправка** писем
- ✅ **API отправка** через Gmail API
- ✅ **Универсальный отправитель** с выбором метода
- ✅ **Массовая отправка** писем
- ✅ **Резервное копирование** токенов
- ✅ **Подробное логирование** всех операций

## 🛠 Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/your-username/gmail-api-tools.git
cd gmail-api-tools
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Настройте Gmail API:
   - Перейдите в [Google Cloud Console](https://console.cloud.google.com/)
   - Создайте новый проект
   - Включите Gmail API
   - Создайте OAuth 2.0 credentials
   - Скачайте `credentials.json` в папку проекта

## 📁 Структура проекта

```
gmail-api-tools/
├── auth.py              # Онлайн аутентификация OAuth 2.0
├── offline_auth.py      # Офлайн аутентификация и управление токенами
├── smtp_sender.py       # Отправка через SMTP
├── universal_sender.py  # Универсальный отправитель
├── examples.py          # Примеры использования всех компонентов
├── requirements.txt     # Зависимости
├── README.md           # Документация
└── credentials.json    # Файл credentials (добавить самостоятельно)
```

## 🚀 Быстрый старт

### 1. Первичная настройка

```python
# Запустите аутентификацию
python auth.py
```

Следуйте инструкциям для получения токена доступа.

### 2. Проверка токена

```python
# Проверьте валидность токена
python offline_auth.py
```

### 3. Отправка тестового письма

```python
# Через API
from universal_sender import UniversalGmailSender

sender = UniversalGmailSender('api', token_file='token.json')
sender.send_email(
    'recipient@example.com',
    'Тестовое письмо',
    'Привет! Это тестовое письмо.'
)
```

```python
# Через SMTP
sender = UniversalGmailSender('smtp', 
    email='your_email@gmail.com',
    password='your_app_password'
)
sender.send_email(
    'recipient@example.com',
    'Тестовое письмо',
    'Привет! Это тестовое письмо.'
)
```

## 📚 Документация

### auth.py - Онлайн аутентификация

Основной файл для получения токена доступа через OAuth 2.0.

```python
from auth import main
main()  # Запуск интерактивной аутентификации
```

### offline_auth.py - Офлайн аутентификация

Класс для работы с сохраненными токенами:

```python
from offline_auth import OfflineGmailAuth

auth = OfflineGmailAuth()

# Проверка токена
if auth.check_token_validity():
    print("✅ Токен валиден")
    
    # Получение информации
    info = auth.get_token_info()
    print(f"Email: {info['email']}")
    
    # Создание сервиса
    service = auth.create_service()
    
    # Резервное копирование
    auth.backup_token()
```

### smtp_sender.py - SMTP отправка

Класс для отправки через SMTP:

```python
from smtp_sender import SMTPGmailSender

sender = SMTPGmailSender(
    email='your_email@gmail.com',
    password='your_app_password'
)

# Отправка одного письма
sender.send_email(
    'recipient@example.com',
    'Тема письма',
    'Текст письма',
    attachment_path='file.pdf'  # опционально
)

# Массовая отправка
recipients = ['user1@example.com', 'user2@example.com']
sender.send_bulk_emails(recipients, 'Тема', 'Текст')
```

### universal_sender.py - Универсальный отправитель

Универсальный класс для отправки с выбором метода:

```python
from universal_sender import UniversalGmailSender

# API метод
sender_api = UniversalGmailSender('api', token_file='token.json')
sender_api.send_email('recipient@example.com', 'Тема', 'Текст')

# SMTP метод
sender_smtp = UniversalGmailSender('smtp', 
    email='your_email@gmail.com',
    password='your_app_password'
)
sender_smtp.send_email('recipient@example.com', 'Тема', 'Текст')

# Массовая отправка
recipients = ['user1@example.com', 'user2@example.com']
sender_api.send_bulk_emails(recipients, 'Тема', 'Текст')
```

## 🔧 Настройка Gmail API

### 1. Создание проекта в Google Cloud Console

1. Перейдите на [Google Cloud Console](https://console.cloud.google.com/)
2. Создайте новый проект
3. Включите Gmail API в разделе "APIs & Services" > "Library"
4. Перейдите в "APIs & Services" > "Credentials"
5. Нажмите "Create Credentials" > "OAuth 2.0 Client IDs"
6. Выберите "Desktop application"
7. Скачайте JSON файл и переименуйте в `credentials.json`

### 2. Настройка SMTP (для SMTP метода)

1. Включите двухфакторную аутентификацию в Google Account
2. Создайте пароль приложения:
   - Перейдите в настройки безопасности Google Account
   - В разделе "Вход в аккаунт Google" выберите "Пароли приложений"
   - Создайте новый пароль для "Почта"
3. Используйте этот пароль в SMTP настройках

## 📝 Примеры использования

### Пример 1: Автоматическая отправка отчетов

```python
from universal_sender import UniversalGmailSender
from datetime import datetime
import pandas as pd

# Создаем отчет
data = {'Колонка1': [1, 2, 3], 'Колонка2': ['A', 'B', 'C']}
df = pd.DataFrame(data)
excel_file = f'report_{datetime.now().strftime("%Y%m%d")}.xlsx'
df.to_excel(excel_file, index=False)

# Отправляем через API
sender = UniversalGmailSender('api', token_file='token.json')
sender.send_email(
    'manager@company.com',
    f'Отчет за {datetime.now().strftime("%d.%m.%Y")}',
    'Отчет во вложении.',
    attachment_path=excel_file
)
```

### Пример 2: Массовая рассылка

```python
from smtp_sender import SMTPGmailSender

# Список получателей
recipients = [
    'user1@example.com',
    'user2@example.com',
    'user3@example.com'
]

sender = SMTPGmailSender('your_email@gmail.com', 'your_app_password')
sender.send_bulk_emails(
    recipients,
    'Важное уведомление',
    'Это важное уведомление для всех пользователей.'
)
```

### Пример 3: Проверка и обновление токена

```python
from offline_auth import OfflineGmailAuth

auth = OfflineGmailAuth()

# Проверяем токен
if auth.check_token_validity():
    print("✅ Токен работает")
    
    # Создаем резервную копию
    auth.backup_token()
    
    # Получаем информацию
    info = auth.get_token_info()
    print(f"Email: {info['email']}")
    print(f"Всего писем: {info['messages_total']}")
else:
    print("❌ Токен невалиден, запустите auth.py")
```

## 🔒 Безопасность

- ✅ Токены сохраняются локально в `token.json`
- ✅ Поддержка резервного копирования токенов
- ✅ Автоматическое обновление истекших токенов
- ✅ Проверка валидности токенов
- ✅ Безопасная работа с паролями приложений

## 📊 Логирование

Все операции логируются с подробной информацией:

```
2024-01-15 10:30:15 [INFO] ✅ Gmail API инициализирован
2024-01-15 10:30:16 [INFO] 📎 Вложение добавлено: report.xlsx
2024-01-15 10:30:17 [INFO] ✅ Письмо отправлено через API на user@example.com
```

## 🐛 Устранение неполадок

### Ошибка: "FileNotFoundError: credentials.json"

**Решение:** Скачайте файл `credentials.json` из Google Cloud Console и поместите в папку проекта.

### Ошибка: "Token expired"

**Решение:** Запустите `offline_auth.py` - токен будет автоматически обновлен.

### Ошибка SMTP: "Authentication failed"

**Решение:** 
1. Убедитесь, что включена двухфакторная аутентификация
2. Используйте пароль приложения, а не обычный пароль
3. Проверьте правильность email и пароля

### Ошибка API: "Invalid Credentials"

**Решение:** Запустите `auth.py` для получения нового токена.

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Создайте Pull Request

## 📄 Лицензия

MIT License - см. файл LICENSE для подробностей.

## 🙏 Благодарности

- Google Gmail API
- Python email libraries
- Python email libraries

---

**Создано с ❤️ для автоматизации работы с Gmail** 