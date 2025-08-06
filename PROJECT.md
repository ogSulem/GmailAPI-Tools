# Gmail API Tools 🚀

**Универсальный инструмент для работы с Gmail API с поддержкой множественных методов аутентификации и отправки писем**

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Gmail API](https://img.shields.io/badge/Gmail-API-red.svg)](https://developers.google.com/gmail/api)

## 🌟 Особенности

### 🔐 **Множественные методы аутентификации**
- **Онлайн аутентификация** через OAuth 2.0 (Google Cloud Console)
- **Офлайн аутентификация** с локальным управлением токенами
- Автоматическое обновление истекших токенов
- Резервное копирование и восстановление токенов

### 📧 **Гибкие методы отправки**
- **Gmail API** - официальный метод Google
- **SMTP** - классический метод через SMTP сервер
- **Универсальный отправитель** с выбором метода на лету

### 🛠 **Дополнительные возможности**
- ✅ Массовая отправка писем
- ✅ Поддержка вложений (Excel, PDF, любые файлы)
- ✅ Подробное логирование всех операций
- ✅ Обработка ошибок и валидация
- ✅ Готовые примеры использования

## 📦 Установка

```bash
# Клонирование репозитория
git clone https://github.com/your-username/gmail-api-tools.git
cd gmail-api-tools

# Установка зависимостей
pip install -r requirements.txt
```

## 🚀 Быстрый старт

### 1. Настройка Gmail API
```bash
# Получение токена доступа
python auth.py
```

### 2. Проверка токена
```bash
# Проверка валидности токена
python offline_auth.py
```

### 3. Тестирование отправки
```bash
# Запуск примеров
python examples.py
```

## 📚 Примеры использования

### Отправка через Gmail API
```python
from universal_sender import UniversalGmailSender

sender = UniversalGmailSender('api', token_file='token.json')
sender.send_email(
    'recipient@example.com',
    'Тема письма',
    'Текст письма',
    attachment_path='file.xlsx'  # опционально
)
```

### Отправка через SMTP
```python
sender = UniversalGmailSender('smtp', 
    email='your_email@gmail.com',
    password='your_app_password'
)
sender.send_email('recipient@example.com', 'Тема', 'Текст')
```

### Массовая рассылка
```python
recipients = ['user1@example.com', 'user2@example.com']
sender.send_bulk_emails(recipients, 'Тема', 'Текст')
```

## 🔧 Настройка

### Gmail API (OAuth 2.0)
1. Перейдите в [Google Cloud Console](https://console.cloud.google.com/)
2. Создайте новый проект
3. Включите Gmail API
4. Создайте OAuth 2.0 credentials
5. Скачайте `credentials.json` в папку проекта

### SMTP (Пароль приложения)
1. Включите двухфакторную аутентификацию
2. Создайте пароль приложения для "Почта"
3. Используйте этот пароль в SMTP настройках

## 📁 Структура проекта

```
gmail-api-tools/
├── auth.py              # Онлайн аутентификация OAuth 2.0
├── offline_auth.py      # Офлайн аутентификация и управление токенами
├── smtp_sender.py       # Отправка через SMTP
├── universal_sender.py  # Универсальный отправитель
├── examples.py          # Примеры использования
├── requirements.txt     # Зависимости
├── README.md           # Подробная документация
└── credentials.json    # Файл credentials (добавить самостоятельно)
```

## 🔒 Безопасность

- ✅ Токены сохраняются локально
- ✅ Поддержка резервного копирования
- ✅ Автоматическое обновление токенов
- ✅ Безопасная работа с паролями приложений
- ✅ Проверка валидности токенов

## 📊 Логирование

Все операции логируются с подробной информацией:

```
2024-01-15 10:30:15 [INFO] ✅ Gmail API инициализирован
2024-01-15 10:30:16 [INFO] 📎 Вложение добавлено: report.xlsx
2024-01-15 10:30:17 [INFO] ✅ Письмо отправлено через API на user@example.com
```

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Создайте Pull Request

## 📄 Лицензия

MIT License - см. файл [LICENSE](LICENSE) для подробностей.

## 🙏 Благодарности

- Google Gmail API
- Python email libraries
- Сообщество Python

---

**Создано с ❤️ для автоматизации работы с Gmail**

⭐ **Если проект вам понравился, поставьте звездочку!** 