#!/usr/bin/env python3
"""
Quick Launch - Simplified UI that starts faster
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import gradio as gr
import numpy as np
from PIL import Image
import time
from chatbot_driver import ChatbotDriver

# Simplified UI that loads faster
class QuickDriveUI:
    def __init__(self):
        self.chatbot = ChatbotDriver()
        self.current_mode = 'careful'
        self.stats = {
            'reward': 0.0,
            'steps': 0,
            'distance': 0.0
        }
        print("✅ Quick UI initialized!")
    
    def get_placeholder_frame(self):
        """Create a placeholder frame while environment loads"""
        # Create a simple colored frame based on mode
        colors = {
            'aggressive': (255, 100, 100),  # Red
            'careful': (100, 255, 100),     # Green
            'smooth': (100, 100, 255),      # Blue
            'efficient': (255, 255, 100)    # Yellow
        }
        color = colors.get(self.current_mode, (150, 150, 150))
        
        # Create image
        img = np.ones((400, 600, 3), dtype=np.uint8)
        img[:] = color
        
        # Add text
        from PIL import ImageDraw, ImageFont
        pil_img = Image.fromarray(img)
        draw = ImageDraw.Draw(pil_img)
        
        text = f"🚗 {self.current_mode.upper()} MODE\n\nEnvironment will load when you click Start"
        draw.text((50, 150), text, fill=(255, 255, 255))
        
        return pil_img
    
    def get_stats_display(self):
        """Get formatted statistics"""
        mode_info = self.chatbot.get_current_mode_info()
        from environment import DRIVING_STYLES
        
        stats = f"""
## 🚗 Current Status

**Mode:** {mode_info['emoji']} **{mode_info['mode'].upper()}**
**Status:** Ready to Drive

---

### 📊 Statistics
- **Episode Reward:** {self.stats['reward']:.2f}
- **Steps:** {self.stats['steps']}
- **Distance:** {self.stats['distance']:.1f}m

---

### ⚙️ Mode Settings
{mode_info['description']}

**Reward Weights:**
"""
        
        weights = DRIVING_STYLES[self.current_mode]
        for key, value in weights.items():
            bar_length = int(value * 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            stats += f"\n- **{key.capitalize()}:** {bar} {value:.2f}"
        
        return stats
    
    def process_chat(self, message, history):
        """Process chat message"""
        if not message:
            return history, self.get_stats_display()
        
        result = self.chatbot.chat(message)
        history.append((message, result['response']))
        
        if result['mode_changed']:
            self.current_mode = result['new_mode']
            print(f"🔄 Mode changed to: {self.current_mode}")
        
        return history, self.get_stats_display()
    
    def start_simulation(self):
        """Start button - will load environment lazily"""
        return self.get_placeholder_frame(), self.get_stats_display(), "Environment will load in real version..."
    
    def create_ui(self):
        """Create the Gradio UI"""
        
        custom_css = """
        .gradio-container {
            font-family: 'Inter', sans-serif !important;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        }
        .main-title {
            text-align: center;
            color: white;
            font-size: 3em;
            font-weight: bold;
            margin-bottom: 20px;
        }
        """
        
        with gr.Blocks(css=custom_css, theme=gr.themes.Soft(), title="Drive by Words") as demo:
            
            gr.HTML("""
                <div class="main-title">
                    🚗 Drive by Words 🗣️
                    <div style="font-size: 0.4em; font-weight: normal; margin-top: 10px;">
                        AI-Powered Conversational Driving Assistant
                    </div>
                </div>
            """)
            
            with gr.Row():
                with gr.Column(scale=6):
                    gr.Markdown("## 🎮 Live Driving Environment")
                    environment_display = gr.Image(
                        label="",
                        type="pil",
                        value=self.get_placeholder_frame(),
                        interactive=False,
                        height=500
                    )
                    
                    with gr.Row():
                        start_btn = gr.Button("▶️ Start Driving", variant="primary")
                        info_text = gr.Textbox(label="Status", value="Click Start to begin!", interactive=False)
                
                with gr.Column(scale=4):
                    gr.Markdown("## 📊 Driving Status")
                    stats_display = gr.Markdown(self.get_stats_display())
                    
                    gr.Markdown("---")
                    
                    gr.Markdown("## 💬 Talk to Your AI Co-Driver")
                    gr.Markdown("""
                    <div style="background: #e0e7ff; padding: 15px; border-radius: 10px; margin-bottom: 15px;">
                        <b>💡 Try saying:</b><br>
                        • "Let's go faster!"<br>
                        • "Drive carefully"<br>
                        • "Make it smooth"<br>
                        • "Be efficient"
                    </div>
                    """)
                    
                    chatbot_interface = gr.Chatbot(
                        value=[],
                        label="",
                        height=400,
                        avatar_images=(None, "🤖")
                    )
                    
                    chat_input = gr.Textbox(
                        placeholder="Type your message... (e.g., 'Let's go faster!')",
                        label="",
                        lines=2
                    )
                    
                    send_btn = gr.Button("🚀 Send", variant="primary")
            
            gr.Markdown("""
                <div style="text-align: center; color: white; margin-top: 20px;">
                    <p>🎓 Built with Gradio & OpenAI | Quick Start Version</p>
                </div>
            """)
            
            # Event handlers
            start_btn.click(
                fn=self.start_simulation,
                outputs=[environment_display, stats_display, info_text]
            )
            
            def chat_handler(message, history):
                if not message:
                    return history, "", self.get_stats_display()
                new_history, new_stats = self.process_chat(message, history)
                # Update frame when mode changes
                new_frame = self.get_placeholder_frame()
                return new_history, "", new_stats
            
            send_btn.click(
                fn=chat_handler,
                inputs=[chat_input, chatbot_interface],
                outputs=[chatbot_interface, chat_input, stats_display]
            )
            
            chat_input.submit(
                fn=chat_handler,
                inputs=[chat_input, chatbot_interface],
                outputs=[chatbot_interface, chat_input, stats_display]
            )
        
        return demo
    
    def launch(self):
        """Launch the UI"""
        demo = self.create_ui()
        print("\n🚀 Launching Quick Start UI...")
        print("📍 This loads MUCH faster - full version with simulation coming soon!\n")
        demo.launch(
            share=False,
            server_name="127.0.0.1",
            server_port=7860,
            show_error=True,
            inbrowser=True
        )


if __name__ == "__main__":
    print("=" * 60)
    print("🚗  DRIVE BY WORDS - QUICK START")
    print("=" * 60)
    print("\n⚡ Starting lightweight version for fast demo...")
    print("   (Full version with real simulation in modern_ui.py)\n")
    
    ui = QuickDriveUI()
    ui.launch()

