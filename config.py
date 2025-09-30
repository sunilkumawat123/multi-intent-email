"""Configuration settings"""

# Email settings (your Gmail)
EMAIL_ADDRESS = "sunilkumawat5600@gmail.com"
EMAIL_PASSWORD = "usml mift hbrd orig"
IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

# Database settings (your PostgreSQL)
DATABASE_URL = "postgresql+asyncpg://postgres:Sunil123@localhost/emailDB"

# AI settings (your Mistral model)
OLLAMA_MODEL = "mistral"

# Intent categories
INTENTS = ["product_info", "user_manual", "installation"]
