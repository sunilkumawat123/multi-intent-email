"""Email service for Gmail operations"""
import imaplib, smtplib, email
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, IMAP_SERVER, SMTP_SERVER, SMTP_PORT

class EmailService:
    def __init__(self):
        print("📧 Email Service Ready")
    
    def read_emails(self):
        """Read unread emails"""
        try:
            imap = imaplib.IMAP4_SSL(IMAP_SERVER)
            imap.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            imap.select("INBOX")
            
            _, messages = imap.search(None, "UNSEEN")
            email_ids = messages[0].split()
            
            emails = []
            for email_id in email_ids[-5:]:  # Last 5 emails
                _, data = imap.fetch(email_id, "(RFC822)")
                msg = email.message_from_bytes(data[0][1])
                
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode(errors='ignore')
                else:
                    body = msg.get_payload(decode=True).decode(errors='ignore')
                
                emails.append({
                    'sender': msg['From'],
                    'subject': msg['Subject'], 
                    'body': body.strip()
                })
            
            imap.close()
            return emails
            
        except Exception as e:
            print(f"❌ Error reading emails: {e}")
            return []
    
    def send_reply(self, to, subject, message):
        """Send reply"""
        try:
            msg = MIMEText(message)
            msg['From'] = EMAIL_ADDRESS
            msg['To'] = to
            msg['Subject'] = f"Re: {subject}"
            
            server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            return True
        except Exception as e:
            print(f"❌ Error sending reply: {e}")
            return False
