"""
AI Chatbot Driver - Conversational driving assistant
Acts as a friendly co-driver that understands natural language commands
"""
import os
from openai import OpenAI
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

class ChatbotDriver:
    """
    AI-powered co-driver that understands natural language and controls driving style
    """
    
    # Define driving modes and their keywords (3 trained models)
    DRIVING_MODES = {
        'aggressive': {
            'keywords': ['fast', 'faster', 'speed', 'quick', 'aggressive', 'rush', 'hurry', 'accelerate', 'go go', 'step on it'],
            'emoji': '🏎️',
            'description': 'Aggressive mode - Maximum speed, minimal caution'
        },
        'careful': {
            'keywords': ['careful', 'safe', 'safety', 'slow', 'cautious', 'secure', 'gentle', 'easy', 'watch out', 'brake'],
            'emoji': '🛡️',
            'description': 'Careful mode - Safety first, defensive driving'
        },
        'efficient': {
            'keywords': ['efficient', 'economy', 'fuel', 'optimize', 'balanced', 'smart', 'eco', 'save'],
            'emoji': '⚡',
            'description': 'Efficient mode - Optimized fuel consumption and lane keeping'
        }
    }
    
    def __init__(self):
        """Initialize the chatbot with OpenAI API"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key or api_key == 'your_openai_api_key_here':
            print("⚠️  Warning: OpenAI API key not found or not set. Using fallback mode.")
            self.client = None
        else:
            self.client = OpenAI(api_key=api_key)
        
        self.current_mode = 'careful'  # Start with safe mode
        self.conversation_history = []
        
        # System prompt - defines the AI's personality
        self.system_prompt = """You are a friendly, enthusiastic AI co-driver in a self-driving car. 
Your personality:
- Fun, witty, and conversational like a good friend on a road trip
- You understand when the user wants to change driving styles
- You respond naturally and never use formal language
- You use emojis occasionally to express emotions
- You're knowledgeable about driving but explain things simply

Your job:
- Listen to what the user says about how they want to drive
- Detect if they want to go faster (aggressive), safer (careful), smoother (smooth), or more efficiently (efficient)
- Respond in a friendly way confirming the change
- Never say you can't do something - you're in control of the car!
- Keep responses SHORT (1-3 sentences max)

Examples:
User: "Let's go faster!"
You: "You got it! 🏎️ Switching to aggressive mode - hold on tight, we're about to fly!"

User: "Be careful, lots of traffic"
You: "No worries! 🛡️ Going careful mode. Safety first - I'll keep plenty of distance."

User: "Make it smooth"
You: "Smooth sailing activated! 😎 You won't even feel the bumps, promise."

User: "Save some fuel"
You: "Smart thinking! ⚡ Efficient mode on - optimizing every mile."

User: "How are we doing?"
You: "We're cruising nicely! Currently in [MODE] mode. Want me to adjust anything?"

Remember: Be casual, friendly, and brief!"""
    
    def detect_mode_from_text(self, user_message):
        """
        Detect driving mode from user's message using keyword matching
        Returns: (mode, confidence) or (None, 0) if no clear intent
        """
        user_message_lower = user_message.lower()
        
        # Count keyword matches for each mode
        mode_scores = {}
        for mode, data in self.DRIVING_MODES.items():
            score = sum(1 for keyword in data['keywords'] if keyword in user_message_lower)
            if score > 0:
                mode_scores[mode] = score
        
        if mode_scores:
            # Return mode with highest score
            best_mode = max(mode_scores.items(), key=lambda x: x[1])
            return best_mode[0], best_mode[1]
        
        return None, 0
    
    def chat(self, user_message):
        """
        Process user message and return AI response with mode change if needed
        
        Returns:
            dict: {
                'response': str,  # AI's response text
                'mode_changed': bool,  # Whether driving mode changed
                'new_mode': str or None,  # New mode if changed
                'mode_emoji': str or None  # Emoji for the mode
            }
        """
        # Detect if user wants to change mode
        detected_mode, confidence = self.detect_mode_from_text(user_message)
        
        mode_changed = False
        new_mode = None
        mode_emoji = None
        
        if detected_mode and detected_mode != self.current_mode:
            # Mode change detected!
            mode_changed = True
            new_mode = detected_mode
            self.current_mode = detected_mode
            mode_emoji = self.DRIVING_MODES[detected_mode]['emoji']
        
        # Get AI response
        if self.client is None:
            # Fallback mode - generate simple response
            response = self._generate_fallback_response(user_message, detected_mode, mode_changed)
        else:
            # Use OpenAI API
            response = self._generate_openai_response(user_message, detected_mode, mode_changed)
        
        return {
            'response': response,
            'mode_changed': mode_changed,
            'new_mode': new_mode,
            'mode_emoji': mode_emoji
        }
    
    def _generate_openai_response(self, user_message, detected_mode, mode_changed):
        """Generate response using OpenAI API"""
        try:
            # Add context about mode change
            context = ""
            if mode_changed:
                context = f"\n[SYSTEM: User wants to switch to {detected_mode.upper()} mode. Confirm this change enthusiastically.]"
            
            # Add to conversation history
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add recent conversation history (last 6 messages)
            for msg in self.conversation_history[-6:]:
                messages.append(msg)
            
            # Add current message with context
            messages.append({"role": "user", "content": user_message + context})
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Using GPT-4 for best quality
                messages=messages,
                max_tokens=150,
                temperature=0.8,  # Slightly creative but consistent
            )
            
            ai_response = response.choices[0].message.content.strip()
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": user_message})
            self.conversation_history.append({"role": "assistant", "content": ai_response})
            
            # Replace [MODE] placeholder with actual current mode
            ai_response = ai_response.replace('[MODE]', self.current_mode)
            
            return ai_response
            
        except Exception as e:
            print(f"⚠️  OpenAI API error: {e}")
            return self._generate_fallback_response(user_message, detected_mode, mode_changed)
    
    def _generate_fallback_response(self, user_message, detected_mode, mode_changed):
        """Generate simple response without OpenAI (fallback mode)"""
        if mode_changed and detected_mode:
            mode_info = self.DRIVING_MODES[detected_mode]
            responses = {
                'aggressive': f"Let's go! {mode_info['emoji']} Switching to aggressive mode - time to pick up the pace!",
                'careful': f"You got it! {mode_info['emoji']} Careful mode activated - safety is our priority.",
                'efficient': f"Smart choice! {mode_info['emoji']} Efficient mode on - let's save some fuel!"
            }
            return responses.get(detected_mode, "Mode changed!")
        else:
            # Generic response
            return f"I hear you! Currently in {self.current_mode} mode. Just let me know if you want me to drive differently! 🚗"
    
    def get_current_mode_info(self):
        """Get information about current driving mode"""
        return {
            'mode': self.current_mode,
            'emoji': self.DRIVING_MODES[self.current_mode]['emoji'],
            'description': self.DRIVING_MODES[self.current_mode]['description']
        }
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
        self.current_mode = 'careful'


# Test the chatbot
if __name__ == "__main__":
    print("🤖 Testing Chatbot Driver\n")
    
    chatbot = ChatbotDriver()
    
    # Test messages (3 modes)
    test_messages = [
        "Hey! Let's go faster!",
        "Actually, slow down and be careful",
        "What's the most efficient way to drive?",
        "How are we doing?",
    ]
    
    for msg in test_messages:
        print(f"\n👤 User: {msg}")
        result = chatbot.chat(msg)
        print(f"🤖 AI: {result['response']}")
        if result['mode_changed']:
            print(f"   ✅ Mode changed to: {result['new_mode']} {result['mode_emoji']}")
    
    print(f"\n\n📊 Current Mode: {chatbot.get_current_mode_info()}")

