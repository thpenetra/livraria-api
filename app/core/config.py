import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    DATABASE_URL: str = os.getenv('DATABASE_URL', 'sqlite:///./app.db')
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'sua_chave_secreta')
    PORT: int = int(os.getenv('PORT', '8000'))


settings = Settings()
