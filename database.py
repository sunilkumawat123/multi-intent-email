"""Database models and operations"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Text, DateTime, Boolean, Float, Integer
from datetime import datetime
from typing import List, Dict, Any
from config import DATABASE_URL
import json

# Database setup
engine = create_async_engine(DATABASE_URL)
SessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession)

class Base(DeclarativeBase):
    pass

class Email(Base):
    __tablename__ = "emails"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    message_id: Mapped[str] = mapped_column(String, unique=True)
    sender: Mapped[str] = mapped_column(String)
    subject: Mapped[str] = mapped_column(String)
    body: Mapped[str] = mapped_column(Text)
    intents: Mapped[str] = mapped_column(String, nullable=True)  # JSON string
    confidence: Mapped[float] = mapped_column(Float, nullable=True)
    template_used: Mapped[str] = mapped_column(String, nullable=True)
    response_sent: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class DatabaseService:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def save_email(self, email_data: Dict) -> Email:
        """Save email to database"""
        email = Email(
            message_id=email_data.get('message_id', ''),
            sender=email_data['sender'],
            subject=email_data['subject'],
            body=email_data['body']
        )
        self.db.add(email)
        await self.db.commit()
        await self.db.refresh(email)
        return email
    
    async def save_classification(self, email_id: int, classification: Dict):
        """Save intent classification"""
        from sqlalchemy import select, update
        
        stmt = update(Email).where(Email.id == email_id).values(
            intents=json.dumps(classification['intents']),
            confidence=classification['confidence'],
            template_used=classification['template_combination']
        )
        await self.db.execute(stmt)
        await self.db.commit()
    
    async def save_response(self, email_id: int, response: str, sent: bool):
        """Save response status"""
        from sqlalchemy import update
        
        stmt = update(Email).where(Email.id == email_id).values(
            response_sent=sent
        )
        await self.db.execute(stmt)
        await self.db.commit()
    
    async def get_recent_emails(self, limit: int = 20) -> List[Dict]:
        """Get recent emails"""
        from sqlalchemy import select
        
        stmt = select(Email).order_by(Email.created_at.desc()).limit(limit)
        result = await self.db.execute(stmt)
        emails = result.scalars().all()
        
        return [
            {
                "id": email.id,
                "sender": email.sender,
                "subject": email.subject,
                "intents": json.loads(email.intents) if email.intents else [],
                "confidence": email.confidence,
                "response_sent": email.response_sent,
                "created_at": email.created_at
            }
            for email in emails
        ]
    
    async def get_stats(self) -> Dict:
        """Get system statistics"""
        from sqlalchemy import select, func
        from datetime import timedelta
        
        today = datetime.utcnow().date()
        
        # Count today's emails
        today_count = await self.db.execute(
            select(func.count(Email.id)).where(
                func.date(Email.created_at) == today
            )
        )
        
        # Count successful responses
        success_count = await self.db.execute(
            select(func.count(Email.id)).where(
                func.date(Email.created_at) == today,
                Email.response_sent == True
            )
        )
        
        total_today = today_count.scalar() or 0
        successful_today = success_count.scalar() or 0
        success_rate = (successful_today / total_today * 100) if total_today > 0 else 0
        
        return {
            "emails_today": total_today,
            "successful_responses": successful_today,
            "success_rate": round(success_rate, 1)
        }

async def get_db():
    """Database session dependency"""
    async with SessionLocal() as session:
        yield session

async def create_tables():
    """Create database tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
