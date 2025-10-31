"""
Modern Beautiful UI for Drive by Words
Split-pane interface: Left = Environment, Right = AI Chatbot
"""
import gradio as gr
import numpy as np
from PIL import Image
import time
import threading
from collections import deque
import io

from environment import AdaptiveDrivingEnv, DRIVING_STYLES
from chatbot_driver import ChatbotDriver
from demo_agent import ModelManager


class DriveByWordsUI:
    """
    Modern UI for Drive by Words with real-time environment and AI chatbot
    """
    
    def __init__(self):
        """Initialize UI components"""
        self.chatbot = ChatbotDriver()
        self.model_manager = ModelManager()
        
        # Current state
        self.current_mode = 'careful'
        self.env = None
        self.obs = None
        self.model = None
        
        # Statistics
        self.episode_reward = 0
        self.step_count = 0
        self.total_distance = 0
        
        # Simulation control
        self.simulation_running = False
        self.simulation_thread = None
        
        # Frame buffer for smooth rendering
        self.frame_buffer = deque(maxlen=1)
        
        # Chat history
        self.chat_history = []
        
        print("🎨 DriveByWords UI Initialized")
    
    def initialize_environment(self, mode='careful'):
        """Initialize or reset the environment with specified mode"""
        if self.env is not None:
            self.env.close()
        
        self.current_mode = mode
        self.env = AdaptiveDrivingEnv(
            reward_weights=DRIVING_STYLES[mode],
            render_mode='rgb_array'
        )
        self.obs, _ = self.env.reset()
        self.model = self.model_manager.get_model(mode)
        
        # Reset stats
        self.episode_reward = 0
        self.step_count = 0
        self.total_distance = 0
        
        print(f"✅ Environment initialized with {mode} mode")
    
    def get_current_frame(self):
        """Get current environment frame as PIL Image"""
        if self.env is None:
            # Return placeholder image
            placeholder = np.ones((400, 600, 3), dtype=np.uint8) * 50
            return Image.fromarray(placeholder)
        
        try:
            rgb_array = self.env.render()
            if rgb_array is not None:
                # Convert to PIL Image
                return Image.fromarray(rgb_array)
            else:
                placeholder = np.ones((400, 600, 3), dtype=np.uint8) * 50
                return Image.fromarray(placeholder)
        except Exception as e:
            print(f"⚠️  Error rendering frame: {e}")
            placeholder = np.ones((400, 600, 3), dtype=np.uint8) * 50
            return Image.fromarray(placeholder)
    
    def simulation_step(self):
        """Perform one simulation step"""
        if self.env is None or self.model is None:
            return
        
        try:
            # Get action from model
            action, _ = self.model.predict(self.obs, deterministic=True)
            
            # Step environment
            self.obs, reward, terminated, truncated, info = self.env.step(action)
            
            # Update statistics
            self.episode_reward += reward
            self.step_count += 1
            
            # Calculate distance traveled (approximate)
            if hasattr(self.env.unwrapped, 'vehicle'):
                speed = self.env.unwrapped.vehicle.speed
                self.total_distance += speed * 0.1  # Approximate distance
            
            # Reset if episode ended
            if terminated or truncated:
                self.obs, _ = self.env.reset()
                print(f"📊 Episode ended - Reward: {self.episode_reward:.2f}, Steps: {self.step_count}")
                self.episode_reward = 0
                self.step_count = 0
        
        except Exception as e:
            print(f"⚠️  Error in simulation step: {e}")
    
    def start_simulation(self):
        """Start the simulation loop"""
        print("▶️  Starting simulation...")
        if self.env is None:
            print("   Initializing environment (this may take a moment)...")
            self.initialize_environment(self.current_mode)
        
        self.simulation_running = True
        print("✅ Simulation started!")
    
    def stop_simulation(self):
        """Stop the simulation loop"""
        self.simulation_running = False
        print("⏸️  Simulation paused")
    
    def get_stats_display(self):
        """Get formatted statistics for display"""
        mode_info = self.chatbot.get_current_mode_info()
        is_demo = self.model_manager.is_demo(self.current_mode)
        
        stats = f"""
## 🚗 Current Status

**Mode:** {mode_info['emoji']} **{mode_info['mode'].upper()}**
**Model Type:** {"🎮 Demo Agent" if is_demo else "🧠 Trained Model"}

---

### 📊 Statistics
- **Episode Reward:** {self.episode_reward:.2f}
- **Steps:** {self.step_count}
- **Distance:** {self.total_distance:.1f}m

---

### ⚙️ Mode Settings
{mode_info['description']}

**Reward Weights:**
"""
        
        # Add weight bars
        weights = DRIVING_STYLES[self.current_mode]
        for key, value in weights.items():
            bar_length = int(value * 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            stats += f"\n- **{key.capitalize()}:** {bar} {value:.2f}"
        
        return stats
    
    def process_chat_message(self, message, history):
        """
        Process user chat message and update driving mode if needed
        
        Args:
            message: User's message
            history: Chat history
        
        Returns:
            Updated history and stats
        """
        if not message or message.strip() == "":
            return history, self.get_stats_display()
        
        # Process with chatbot
        result = self.chatbot.chat(message)
        
        # Update history
        history.append((message, result['response']))
        
        # Change mode if detected
        if result['mode_changed'] and result['new_mode']:
            new_mode = result['new_mode']
            print(f"🔄 Changing mode: {self.current_mode} → {new_mode}")
            
            # Reinitialize environment with new mode
            self.initialize_environment(new_mode)
            
            # Update model
            if hasattr(self.model, 'set_mode'):
                self.model.set_mode(new_mode)
        
        return history, self.get_stats_display()
    
    def continuous_update(self):
        """Generator for continuous updates (for real-time rendering)"""
        while True:
            if self.simulation_running:
                # Perform simulation step
                self.simulation_step()
                
                # Get current frame
                frame = self.get_current_frame()
                stats = self.get_stats_display()
                
                yield frame, stats
            else:
                # Just update stats when paused
                frame = self.get_current_frame()
                stats = self.get_stats_display()
                yield frame, stats
            
            # Control update rate (10 FPS)
            time.sleep(0.1)
    
    def create_ui(self):
        """Create the Gradio UI"""
        
        # Custom CSS for beautiful modern design
        custom_css = """
        /* Main theme colors */
        :root {
            --primary-color: #6366f1;
            --secondary-color: #8b5cf6;
            --success-color: #10b981;
            --danger-color: #ef4444;
            --warning-color: #f59e0b;
            --dark-bg: #1f2937;
            --light-bg: #f9fafb;
        }
        
        /* Main container */
        .gradio-container {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        }
        
        /* Title styling */
        .main-title {
            text-align: center;
            color: white;
            font-size: 3em;
            font-weight: bold;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            margin-bottom: 20px;
            animation: fadeInDown 1s;
        }
        
        /* Card styling */
        .environment-card, .chat-card, .stats-card {
            background: white;
            border-radius: 20px;
            padding: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s ease;
        }
        
        .environment-card:hover, .chat-card:hover {
            transform: translateY(-5px);
        }
        
        /* Environment display */
        .environment-display {
            border: 3px solid var(--primary-color);
            border-radius: 15px;
            overflow: hidden;
            background: #000;
        }
        
        /* Chat interface */
        .chat-interface {
            height: 600px;
            border-radius: 15px;
            overflow-y: auto;
        }
        
        /* Buttons */
        .control-button {
            background: linear-gradient(135deg, var(--primary-color), var(--secondary-color)) !important;
            color: white !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 12px 24px !important;
            font-weight: bold !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4) !important;
        }
        
        .control-button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.6) !important;
        }
        
        /* Stats display */
        .stats-display {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        
        /* Animations */
        @keyframes fadeInDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes pulse {
            0%, 100% {
                transform: scale(1);
            }
            50% {
                transform: scale(1.05);
            }
        }
        
        /* Mode indicator */
        .mode-indicator {
            background: var(--success-color);
            color: white;
            padding: 10px 20px;
            border-radius: 25px;
            font-weight: bold;
            display: inline-block;
            animation: pulse 2s infinite;
        }
        
        /* Scrollbar styling */
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: var(--primary-color);
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: var(--secondary-color);
        }
        """
        
        with gr.Blocks(css=custom_css, theme=gr.themes.Soft(), title="Drive by Words") as demo:
            
            # Title
            gr.HTML("""
                <div class="main-title">
                    🚗 Drive by Words 🗣️
                    <div style="font-size: 0.4em; font-weight: normal; margin-top: 10px;">
                        AI-Powered Conversational Driving Assistant
                    </div>
                </div>
            """)
            
            # Main layout - Two columns
            with gr.Row():
                # LEFT COLUMN - Environment Display (60% width)
                with gr.Column(scale=6):
                    gr.Markdown("## 🎮 Live Driving Environment", elem_classes="section-title")
                    
                    # Environment video/image display
                    environment_display = gr.Image(
                        label="",
                        type="pil",
                        interactive=False,
                        elem_classes="environment-display",
                        height=500
                    )
                    
                    # Control buttons
                    with gr.Row():
                        start_btn = gr.Button("▶️ Start Driving", variant="primary", elem_classes="control-button")
                        stop_btn = gr.Button("⏸️ Pause", variant="secondary", elem_classes="control-button")
                        reset_btn = gr.Button("🔄 Reset", variant="stop", elem_classes="control-button")
                
                # RIGHT COLUMN - Chat and Stats (40% width)
                with gr.Column(scale=4):
                    # Stats display
                    gr.Markdown("## 📊 Driving Status", elem_classes="section-title")
                    stats_display = gr.Markdown(
                        self.get_stats_display(),
                        elem_classes="stats-display"
                    )
                    
                    gr.Markdown("---")
                    
                    # Chatbot
                    gr.Markdown("## 💬 Talk to Your AI Co-Driver", elem_classes="section-title")
                    gr.Markdown("""
                    <div style="background: #e0e7ff; padding: 15px; border-radius: 10px; margin-bottom: 15px;">
                        <b>💡 Try saying:</b><br>
                        • "Let's go faster!"<br>
                        • "Drive carefully, there's traffic"<br>
                        • "What's the most efficient way?"<br>
                        • "How are we doing?"
                    </div>
                    """)
                    
                    chatbot_interface = gr.Chatbot(
                        value=[],
                        label="",
                        height=400,
                        elem_classes="chat-interface",
                        avatar_images=(None, "🤖")
                    )
                    
                    chat_input = gr.Textbox(
                        placeholder="Type your message here... (e.g., 'Let's drive faster!')",
                        label="",
                        lines=2
                    )
                    
                    send_btn = gr.Button("🚀 Send", variant="primary", elem_classes="control-button")
            
            # Footer
            gr.Markdown("""
                <div style="text-align: center; color: white; margin-top: 30px; padding: 20px;">
                    <p style="font-size: 1.2em;">
                        🎓 Reinforcement Learning Project | Built with ❤️ using Gradio & OpenAI
                    </p>
                </div>
            """)
            
            # Event handlers
            
            # Don't initialize environment on load - wait for user to click Start
            # This makes the UI load much faster
            def on_load():
                return self.get_current_frame(), self.get_stats_display()
            
            demo.load(
                fn=on_load,
                outputs=[environment_display, stats_display]
            )
            
            # Start simulation
            def start_simulation_handler():
                self.start_simulation()
                return self.get_current_frame(), self.get_stats_display()
            
            start_btn.click(
                fn=start_simulation_handler,
                outputs=[environment_display, stats_display]
            )
            
            # Stop simulation
            def stop_simulation_handler():
                self.stop_simulation()
                return self.get_stats_display()
            
            stop_btn.click(
                fn=stop_simulation_handler,
                outputs=[stats_display]
            )
            
            # Reset environment
            def reset_handler():
                self.initialize_environment(self.current_mode)
                return self.get_current_frame(), self.get_stats_display()
            
            reset_btn.click(
                fn=reset_handler,
                outputs=[environment_display, stats_display]
            )
            
            # Chat message handling
            def chat_handler(message, history):
                if not message:
                    return history, "", self.get_stats_display()
                
                # Process message
                new_history, new_stats = self.process_chat_message(message, history)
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
            
            # Continuous update loop for environment
            def update_loop():
                while True:
                    if self.simulation_running and self.env is not None:
                        self.simulation_step()
                    time.sleep(0.1)  # 10 FPS
                    yield self.get_current_frame(), self.get_stats_display()
            
            # Auto-refresh environment display
            demo.load(
                fn=update_loop,
                outputs=[environment_display, stats_display],
                every=0.1
            )
        
        return demo
    
    def launch(self, **kwargs):
        """Launch the UI"""
        demo = self.create_ui()
        print("\n🚀 Launching DriveByWords UI...")
        print("📍 Open your browser to interact with the AI co-driver!\n")
        demo.launch(**kwargs)


# Main entry point
if __name__ == "__main__":
    # Create and launch UI
    ui = DriveByWordsUI()
    ui.launch(
        share=False,  # Set to True to create public link
        server_name="127.0.0.1",
        server_port=7870,
        show_error=True
    )

