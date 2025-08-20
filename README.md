# Gmail API Tools ✉️🚀

Надёжный и удобный набор инструментов для работы с Gmail: аутентификация (2 режима), автообновление токенов, отправка писем через Gmail API и SMTP, вложения, массовые рассылки. Сфокусирован на простоте интеграции и долгосрочной, бесперебойной работе.

<p align="left">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.8%2B-3776AB.svg?logo=python&logoColor=white"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/License-MIT-4c1.svg"></a>
  <a href="https://developers.google.com/gmail/api"><img alt="Gmail API" src="https://img.shields.io/badge/Gmail-API-DB4437.svg?logo=gmail&logoColor=white"></a>
</p>

---

## 🔎 Зачем это нужно
- Быстро подключиться к Gmail API без боли.
- Авторизоваться один раз — и забыть: токены обновляются сами.
- Выбрать удобный способ аутентификации (локально в один клик, либо «ссылка+код» для удалённых сценариев).
- Отправлять письма «как человек» (Gmail API) или «как сервер» (SMTP) — одним универсальным интерфейсом.

---

## 📚 Содержание
- [Возможности](#-возможности)
- [Архитектура](#-архитектура)
- [Установка](#-установка)
- [Подготовка Gmail API](#-подготовка-gmail-api)
- [Аутентификация (2 варианта)](#-аутентификация-2-варианта)
- [Автообновление токенов](#-автообновление-токенов)
- [Отправка писем через Gmail API](#-отправка-писем-через-gmail-api)
- [Отправка писем через SMTP](#-отправка-писем-через-smtp)
- [Примеры](#-примеры)
- [Структура проекта](#-структура-проекта)
- [Безопасность](#-безопасность)
- [FAQ](#-faq)
- [Лицензия](#-лицензия)

---

## ✅ Возможности
- Два варианта аутентификации:
  - Локальный сервер (автоматически откроет браузер)
  - Удалённая ссылка (сгенерируйте ссылку, получите код)
- Автообновление токенов (refresh token) — бесшовно, без участия пользователя
- Отправка писем через:
  - Gmail API (официальный, безопасный способ)
  - SMTP (с паролем приложения)
- Поддержка вложений и массовых рассылок
- Подробное логирование

---

## 🧭 Архитектура

```mermaid
graph TD
  A[auth_local.py] -->|создаёт| T[token.json]
  B[auth_remote.py] -->|создаёт| T
  subgraph Common
    U["auth_utils.py<br/>- get_valid_credentials<br/>- check_token_info<br/>- save_credentials"]
  end
  T --> U
  U --> G["universal_sender.py<br/>(Gmail API)"]
  S[smtp_sender.py]:::smtp
  G --> Mail
  S --> Mail

  classDef smtp fill:#ffd9b3,stroke:#f0a64f,color:#333
```

- `auth_local.py` и `auth_remote.py` отвечают только за получение первичного токена.
- `auth_utils.py` централизует автообновление токенов и их диагностику.
- `universal_sender.py` отправляет через Gmail API, читая и обновляя токен при надобности.
- `smtp_sender.py` отправляет через SMTP (пароль приложения).

---

## 🛠 Установка
```bash
pip install -r requirements.txt
```
Положите `credentials.json` (OAuth 2.0 Client ID типа Desktop) в корень проекта.

---

## 🧰 Подготовка Gmail API
1. Откройте Google Cloud Console → APIs & Services → Enable APIs & Services → включите Gmail API.
2. Создайте OAuth 2.0 Client ID (тип Desktop Application).
3. Скачайте `credentials.json` и положите рядом с кодом.

---

## 🔐 Аутентификация (2 варианта)
Оба варианта создают `token.json` и включают автообновление (refresh token).

### Вариант 1: локальный сервер (на своём ПК)
```bash
python auth_local.py
```
- Откроется браузер, подтвердите доступ — готово.

### Вариант 2: удалённая ссылка (для заказчиков)
```bash
python auth_remote.py
```
- В консоли появится ссылка → перейдите → получите код → вставьте в консоль.

### Проверка статуса токена
```python
from auth_utils import check_token_info
print(check_token_info())
```

---

## ♻️ Автообновление токенов
- Работает автоматически в `auth_utils.get_valid_credentials()`.
- При каждом использовании Gmail API токен проверяется и, если нужно, обновляется и сохраняется обратно в `token.json`.
- Никаких «повторных авторизаций раз в неделю» — система поддерживает токен в актуальном состоянии.

---

## ✉️ Отправка писем через Gmail API
Минимальный пример:
```python
from universal_sender import UniversalGmailSender

sender = UniversalGmailSender('api', token_file='token.json')
sender.send_email(
    to_email='recipient@example.com',
    subject='Привет из Gmail API Tools',
    body='Это письмо отправлено через Gmail API.'
)
```
С вложением:
```python
sender.send_email(
    to_email='recipient@example.com',
    subject='Отчет',
    body='См. вложение',
    attachment_path='report.xlsx'
)
```
Массовая отправка:
```python
recipients = ['a@example.com', 'b@example.com', 'c@example.com']
sender.send_bulk_emails(recipients, 'Новости', 'Здравствуйте! Это рассылка.')
```

---

## 📨 Отправка через SMTP (пароль приложения)
```python
from smtp_sender import SMTPGmailSender

sender = SMTPGmailSender(
    email='your_email@gmail.com',
    password='your_app_password'  # пароль приложения из настроек Google
)
sender.send_email('recipient@example.com', 'SMTP тест', 'Привет!')
```
Подсказки:
- Включите двухфакторную аутентификацию в аккаунте Google.
- Создайте «пароль приложения» для Почты и используйте его, а не обычный пароль.

---

## 🧪 Примеры
Запустите полноценные, самодостаточные примеры:
```bash
python examples.py
```

---

## 🗂 Структура проекта
```
Gmail API Tools/
├── auth_local.py        # Локальная авторизация (run_local_server)
├── auth_remote.py       # Удалённая авторизация (ссылка + код)
├── auth_utils.py        # Общее: автообновление и утилиты токенов
├── universal_sender.py  # Отправка через Gmail API (читает/обновляет token.json)
├── smtp_sender.py       # Отправка через SMTP (пароль приложения)
├── examples.py          # Примеры использования
├── requirements.txt     # Зависимости
├── LICENSE              # MIT
└── README.md            # Эта документация
```

---

## 🔐 Безопасность
- Никогда не коммитьте `credentials.json` и `token.json` в публичный репозиторий — правила уже добавлены в `.gitignore`.
- Для SMTP используйте только «пароль приложения».
- Ограничивайте доступ к машинам/скриптам, где лежит `token.json`.

---

## ❓ FAQ
**Q: Через неделю получаю invalid_grant. Что делать?**  
A: В проекте реализовано автообновление через refresh token. Убедитесь, что `token.json` создан через один из скриптов (`auth_local.py`/`auth_remote.py`). При отправке писем вызывается `get_valid_credentials()` — токен будет обновлён автоматически.

**Q: Можно ли использовать только SMTP?**  
A: Да. Используйте `smtp_sender.py` и пароль приложения Google.

**Q: Можно ли отправлять вложения?**  
A: Да, укажите `attachment_path` в методе `send_email`.

---

## 📄 Лицензия
MIT — свободно используйте, форкайте, дополняйте. Если инструмент оказался полезен — поставьте ⭐️ в репозитории! 