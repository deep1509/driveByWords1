# 🚗 Drive by Words - Setup Guide

## Modern AI-Powered Conversational Driving Interface

This guide will help you set up and run the beautiful modern UI with AI chatbot integration.

---

## 📋 Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- OpenAI API key (for chatbot functionality)

---

## 🚀 Quick Setup

### 1. Install Dependencies

From the `drive-by-words` directory, run:

```bash
pip install -r requirements.txt
```

Or if you're using the virtual environment:

```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set Up OpenAI API Key

1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Open the `.env` file in the `drive-by-words` directory
3. Replace `your_openai_api_key_here` with your actual API key:

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
```

**Important:** Keep your API key secure and never commit it to version control!

### 3. Launch the UI

Simply run:

```bash
python launch_ui.py
```

Or:

```bash
python src/modern_ui.py
```

The UI will automatically open in your default browser at `http://127.0.0.1:7860`

---

## 🎮 How to Use

### Interface Overview

The UI is split into two main sections:

**Left Side (60%):** 
- Live highway environment visualization
- Real-time rendering of the autonomous agent driving
- Control buttons (Start, Pause, Reset)

**Right Side (40%):**
- Current driving statistics and mode indicator
- AI chatbot interface for natural language interaction
- Chat history

### Talking to Your AI Co-Driver

The AI understands natural language! Try these commands:

**Go Faster (Aggressive Mode):**
- "Let's go faster!"
- "Speed up, we're in a hurry"
- "Drive more aggressively"
- "Step on it!"

**Drive Safely (Careful Mode):**
- "Be careful, there's traffic"
- "Drive safely please"
- "Slow down and watch out"
- "Let's be cautious"

**Smooth Ride (Smooth Mode):**
- "Make it smooth"
- "I want a comfortable ride"
- "Drive steadily, no jerks"
- "Keep it chill"

**Fuel Efficient (Efficient Mode):**
- "What's the most efficient way?"
- "Save some fuel"
- "Drive economically"
- "Optimize the route"

**General Chat:**
- "How are we doing?"
- "What mode are we in?"
- "Show me the stats"

### Driving Modes

🔴 **Aggressive Mode**
- Priority: Speed (70%)
- Behavior: Fast acceleration, takes calculated risks
- Use when: You need to reach destination quickly

🟢 **Careful Mode** (Default)
- Priority: Safety (60%)
- Behavior: Maintains safe distance, defensive driving
- Use when: Heavy traffic, bad weather, prioritizing safety

🔵 **Smooth Mode**
- Priority: Comfort (50%)
- Behavior: Minimal lane changes, gradual acceleration/braking
- Use when: Passengers prefer comfort, long highway drives

🟡 **Efficient Mode**
- Priority: Fuel efficiency (40%)
- Behavior: Optimized speed, smart lane keeping
- Use when: Saving fuel, eco-friendly driving

---

## 🎪 Demo Mode (Without Trained Models)

**Good news!** The UI works perfectly even while your models are still training!

When no trained models are available, the system automatically uses **Demo Agents** that simulate different driving behaviors using intelligent random policies. Each mode has biased action selection that mimics the expected behavior:

- **Aggressive Demo:** Frequently chooses acceleration actions
- **Careful Demo:** Prefers maintaining current speed and safe distances
- **Smooth Demo:** Avoids sudden lane changes
- **Efficient Demo:** Balances all behaviors

This means you can:
✅ Demo the full UI and chat experience
✅ Show mode switching functionality  
✅ Test the environment rendering
✅ Develop and test chat prompts
✅ Swap in trained models later with zero code changes

---

## 🔧 Troubleshooting

### Issue: "OpenAI API key not found"
**Solution:** Make sure you've set up the `.env` file with your API key. The chatbot will work in fallback mode (with predefined responses) without the API key.

### Issue: Environment not rendering
**Solution:** Make sure `highway-env` and `pygame` are properly installed:
```bash
pip install highway-env pygame
```

### Issue: Gradio interface not opening
**Solution:** 
1. Check if port 7860 is available
2. Try accessing manually: `http://127.0.0.1:7860`
3. Check firewall settings

### Issue: Models not found
**Solution:** This is normal during development! The system will automatically use demo agents. Train your models using:
```bash
python src/train.py --style aggressive
python src/train.py --style careful
python src/train.py --style smooth
python src/train.py --style efficient
```

---

## 📂 File Structure

```
drive-by-words/
├── src/
│   ├── modern_ui.py          # Main UI implementation
│   ├── chatbot_driver.py     # AI chatbot with OpenAI integration
│   ├── demo_agent.py         # Demo agents for testing
│   ├── environment.py        # Custom highway environment
│   ├── train.py              # Model training scripts
│   └── ...
├── models/                   # Trained models (created during training)
├── launch_ui.py             # Quick launch script
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (API keys)
└── SETUP_GUIDE.md          # This file
```

---

## 🎨 Customization

### Change UI Theme
Edit `modern_ui.py` and modify the `custom_css` variable to change colors, fonts, and styling.

### Adjust Chatbot Personality
Edit `chatbot_driver.py` and modify the `system_prompt` to change how the AI responds.

### Modify Driving Modes
Edit `environment.py` and adjust the `DRIVING_STYLES` dictionary to change reward weights.

---

## 🚀 Next Steps

1. **Train Your Models:** Once you have this UI working, start training your PPO models for each driving style
2. **Integrate Trained Models:** The system will automatically detect and use trained models once they're available
3. **Customize Prompts:** Experiment with different chatbot personalities and responses
4. **Share Your Demo:** Use `share=True` in the launch script to create a public Gradio link

---

## 📚 Additional Resources

- [Gradio Documentation](https://gradio.app/docs/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [Highway-Env Documentation](https://highway-env.farama.org/)
- [Stable-Baselines3 Documentation](https://stable-baselines3.readthedocs.io/)

---

## 💡 Tips for Best Experience

1. **OpenAI API Usage:** The chatbot uses GPT-4o-mini which is very cost-effective. Typical conversation costs < $0.01
2. **Performance:** For smooth 30 FPS rendering, make sure your system has adequate resources
3. **Training:** Models typically need 500k-1M steps for good performance (varies by mode)
4. **Experimentation:** Try different phrasings to see how well the AI understands natural language!

---

## 🎉 Enjoy!

You now have a beautiful, modern AI-powered driving interface! Have fun experimenting with different driving styles and chatting with your AI co-driver!

Questions or issues? Check the troubleshooting section above or review the code comments for more details.

**Happy Driving! 🚗💨**

