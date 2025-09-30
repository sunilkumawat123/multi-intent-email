"""Intent classification using Mistral with default fallback"""
import ollama
from config import OLLAMA_MODEL, INTENTS

class IntentClassifier:
    def classify(self, email_body):
        """Classify multiple intents with default fallback"""
        
        # Handle empty or invalid email body
        if not email_body or email_body.strip() == "":
            print("⚠️ Empty email body, using default")
            return ["default"]
        
        try:
            prompt = f"""Find ALL intents in this email: {email_body}
            
Available intents: {', '.join(INTENTS)}

Return only intent names separated by commas.
If no intents match, return: default
Example: product_info, installation"""

            response = ollama.chat(
                model=OLLAMA_MODEL,
                messages=[{'role': 'user', 'content': prompt}],
                options={'temperature': 0.2}  # Lower temperature for consistency
            )
            
            result = response['message']['content'].lower().strip()
            print(f"🤖 AI Response: '{result}'")
            
            found_intents = []
            
            # Check for specific intents first
            for intent in INTENTS:
                if intent in result:
                    found_intents.append(intent)
                    print(f"✅ Found intent: {intent}")
            
            # If specific intents found, return them
            if found_intents:
                print(f"🎯 Final intents: {found_intents}")
                return found_intents
            
            # Check if AI explicitly said "default" or no intents match
            if "default" in result or "no" in result:
                print("🔄 AI detected no specific intents, using default")
                return ["default"]
            
            # If nothing found, fall back to keyword matching
            print("🔄 AI unclear, trying keyword fallback...")
            return self._keyword_fallback(email_body)
            
        except Exception as e:
            print(f"❌ AI Classification failed: {e}")
            print("🔄 Falling back to keyword matching...")
            return self._keyword_fallback(email_body)
    
    def _keyword_fallback(self, email_body):
        """Fallback keyword-based classification"""
        body_lower = email_body.lower()
        intents = []
        
        # Enhanced keyword matching
        product_keywords = ['product', 'price', 'info', 'buy', 'purchase', 'cost', 'details', 'specification', 'feature']
        manual_keywords = ['manual', 'guide', 'help', 'documentation', 'how to', 'instruction', 'tutorial', 'usage']
        install_keywords = ['install', 'setup', 'configure', 'deployment', 'implementation', 'service']
        
        if any(w in body_lower for w in product_keywords):
            intents.append('product_info')
            print(f"🔍 Keyword match: product_info")
            
        if any(w in body_lower for w in manual_keywords):
            intents.append('user_manual')
            print(f"🔍 Keyword match: user_manual")
            
        if any(w in body_lower for w in install_keywords):
            intents.append('installation')
            print(f"🔍 Keyword match: installation")
        
        # If no keywords match, use default
        if not intents:
            print("🔄 No keyword matches found, using default")
            return ["default"]
        
        print(f"🎯 Keyword-based intents: {intents}")
        return intents
    
    def get_classification_summary(self, intents):
        """Get a summary of classification results"""
        if not intents:
            return "No classification result"
        elif "default" in intents:
            return "Default template (no specific intent detected)"
        elif len(intents) == 1:
            return f"Single intent: {intents[0].replace('_', ' ')}"
        else:
            intent_names = [intent.replace('_', ' ') for intent in intents]
            return f"Multiple intents: {', '.join(intent_names)}"
