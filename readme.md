# Email Intelligence System

Automated email processing with AI intent classification and template responses.

## Quick Setup

1. **Install dependencies:**
pip install -r requirements.txt

text

2. **Setup database:**
python setup.py

text

3. **Start system:**
python main.py

text

4. **Access API:** http://localhost:8000

## Features

- ✅ Automatic Gmail monitoring (every 5 minutes)
- ✅ Multi-intent AI classification with Mistral
- ✅ Dynamic template combinations
- ✅ PostgreSQL data storage
- ✅ Real-time processing

## API Endpoints

- `GET /` - System status
- `POST /check-emails` - Manual email check
- `GET /recent-emails` - View recent emails
- `GET /stats` - System statistics
🚀 How to Run
bash
# 1. Setup database
python setup.py

# 2. Start system
python main.py

# 3. Check status
curl http://localhost:8000

# 4. View recent emails  
curl http://localhost:8000/recent-emails