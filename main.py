"""Main email processing system"""
import time
from email_service import EmailService
from intent_classifier import IntentClassifier
from template_manager import TemplateManager

class EmailSystem:
    def __init__(self):
        self.email_service = EmailService()
        self.classifier = IntentClassifier()
        self.template_manager = TemplateManager()
    
    def process_emails(self):
        """Process emails"""
        print("🔄 Checking emails...")
        
        emails = self.email_service.read_emails()
        if not emails:
            print("📭 No new emails")
            return
        
        print(f"📬 Found {len(emails)} emails")
        
        for email_data in emails:
            print(f"📧 From: {email_data['sender']}")
            
            # Classify intents
            intents = self.classifier.classify(email_data['body'])
            print(f"🎯 Intents: {intents}")
            
            # Generate response
            response = self.template_manager.generate_response(intents)
            
            # Send reply
            success = self.email_service.send_reply(
                email_data['sender'],
                email_data['subject'],
                response
            )
            
            if success:
                print("✅ Reply sent!")
            else:
                print("❌ Reply failed!")

if __name__ == "__main__":
    print("🚀 Email Intelligence System")
    system = EmailSystem()
    
    while True:
        try:
            system.process_emails()
            time.sleep(30)  # Wait 30 seconds
        except KeyboardInterrupt:
            print("\n🛑 System stopped")
            break
