"""Template management for single and multiple intents with default fallback"""
import os
from config import INTENTS

class TemplateManager:
    def __init__(self):
        # Load templates from files if they exist, otherwise use defaults
        self.templates = self._load_templates()
        print(f"📋 Templates loaded: {list(self.templates.keys())}")
    
    def _load_templates(self):
        """Load templates from files or use defaults"""
        templates = {}
        
        # Load the 3 main intents + default
        all_intents = INTENTS + ["default"]  # Add default to the list
        
        # Try to load from files first
        for intent in all_intents:
            template_file = f"templates/{intent}.txt"
            if os.path.exists(template_file):
                try:
                    with open(template_file, 'r', encoding='utf-8') as f:
                        templates[intent] = f.read().strip()
                    print(f"✅ Loaded {intent} from file")
                except Exception as e:
                    print(f"⚠️ Error loading {intent}.txt: {e}")
                    templates[intent] = self._get_default_template(intent)
            else:
                templates[intent] = self._get_default_template(intent)
                print(f"📝 Using default template for {intent}")
        
        return templates
    
    def _get_default_template(self, intent):
        """Get default template if file doesn't exist"""
        defaults = {
            "product_info": """Thank you for your product inquiry!

We offer:
• High-quality products
• Competitive pricing
• Expert support

Please let us know your requirements.""",

            "user_manual": """Thank you for requesting our user manual!

We'll provide:
• Complete setup guide
• Usage instructions
• Troubleshooting tips

The manual will be sent shortly.""",

            "installation": """Thank you for your installation inquiry!

Our service includes:
• Professional installation
• Setup and testing
• Ongoing support

We'll contact you soon.""",

            "default": """Thank you for contacting us!

We have received your message and our team will review it carefully. We typically respond within 24 hours during business days.

For urgent matters, please contact us directly:
• Phone: +91-XXXX-XXXXXX
• Email: support@company.com

We appreciate your business and look forward to helping you."""
        }
        return defaults.get(intent, "Thank you for your inquiry. We'll respond shortly.")
    
    def generate_response(self, intents, sender=""):
        """Generate response from single or multiple intents, with default fallback"""
        
        # Extract customer name from sender if possible
        customer_name = "Customer"
        if sender and "@" in sender:
            name_part = sender.split("@")[0]
            if "<" in sender:
                # Handle format: "John Doe <john@email.com>"
                name_part = sender.split("<")[0].strip().strip('"')
            customer_name = name_part.replace(".", " ").title() if name_part else "Customer"
        
        # Handle empty or invalid intents - use default
        if not intents or len(intents) == 0:
            print("⚠️ No intents provided, using default template")
            intents = ["default"]
        
        # Handle case where intent classifier returns unknown intents
        valid_intents = []
        for intent in intents:
            if intent in self.templates:
                valid_intents.append(intent)
            else:
                print(f"⚠️ Unknown intent '{intent}', will use default")
        
        # If no valid intents found, use default
        if not valid_intents:
            print("⚠️ No valid intents found, using default template")
            valid_intents = ["default"]
        
        intents = valid_intents
        print(f"📝 Generating response for intents: {intents}")
        print(f"👤 Customer name: {customer_name}")
        
        # SINGLE INTENT (including default)
        if len(intents) == 1:
            intent = intents[0]
            template_content = self.templates[intent]
            
            response = f"Dear {customer_name},\n\n{template_content}\n\nBest regards,\nSupport Team"
            
            if intent == "default":
                print(f"✅ Default template response generated ({len(response)} chars)")
            else:
                print(f"✅ Single intent '{intent}' response generated ({len(response)} chars)")
            
            return response
        
        # MULTIPLE INTENTS - Combine templates (excluding default)
        # If default is mixed with other intents, remove default
        if "default" in intents and len(intents) > 1:
            intents = [intent for intent in intents if intent != "default"]
            print(f"🔄 Removed default from multi-intent, using: {intents}")
        
        print(f"🔄 Combining {len(intents)} intents")
        
        response = f"Dear {customer_name},\n\n"
        response += "Thank you for your comprehensive inquiry! We're happy to address all your questions:\n\n"
        
        for i, intent in enumerate(intents, 1):
            template_content = self.templates[intent]
            
            # Create section header
            section_title = intent.replace('_', ' ').title()
            response += f"🔹 {section_title}:\n"
            response += f"{template_content}\n\n"
        
        response += "We hope this covers everything you need! If you have any additional questions, please don't hesitate to ask.\n\n"
        response += "Best regards,\nSupport Team"
        
        print(f"✅ Multi-intent response generated ({len(response)} chars)")
        return response
    
    def get_intent_summary(self, intents):
        """Get a summary of what intents were detected"""
        if not intents:
            return "No intents detected (using default)"
        elif len(intents) == 1:
            if intents[0] == "default":
                return "Default template (no specific intent matched)"
            else:
                return f"Single intent: {intents[0].replace('_', ' ')}"
        else:
            intent_names = [intent.replace('_', ' ') for intent in intents if intent != "default"]
            return f"Multiple intents: {', '.join(intent_names)}"
