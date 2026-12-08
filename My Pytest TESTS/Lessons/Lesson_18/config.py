import os
import dotenv

# Загружаем переменные окружения из файла .env
dotenv.load_dotenv()

# Параметры SSH
PHONE = os.getenv('PHONE')
SMS_CODE = os.getenv('SMS_CODE')
