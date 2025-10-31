# 🚀 Quick Start Guide

## Get Up and Running in 3 Steps!

### Step 1: Install Dependencies

```bash
# Option A: Using the installation script (Recommended)
chmod +x install_and_launch.sh
./install_and_launch.sh

# Option B: Manual installation
pip install -r requirements.txt
# or if using venv:
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Set Up OpenAI API Key

1. Get your API key from: https://platform.openai.com/api-keys
2. Edit the `.env` file in this directory
3. Replace `your_openai_api_key_here` with your actual key:

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
```

**Note:** The system works without OpenAI API (using fallback responses), but the chatbot experience is much better with it!

### Step 3: Launch the UI

```bash
python3 launch_ui.py
```

The UI will automatically open in your browser at `http://127.0.0.1:7860`

---

## 🎮 How to Use

### Controls
- **▶️ Start Driving:** Begin the simulation
- **⏸️ Pause:** Pause the simulation
- **🔄 Reset:** Reset the environment

### Chat with Your AI Co-Driver

Just type naturally in the chat box! Try:

- "Let's go faster!" → Switches to **Aggressive** mode 🔴
- "Drive carefully" → Switches to **Careful** mode 🟢
- "Make it smooth" → Switches to **Smooth** mode 🔵
- "Be efficient" → Switches to **Efficient** mode 🟡

### What You'll See

**Left Side:**
- Real-time highway environment
- Your AI agent driving the car
- Other vehicles and traffic

**Right Side:**
- Current driving mode and statistics
- Reward weights visualization
- Chat interface with AI co-driver

---

## 🎪 Demo Mode

**Good news!** The UI works perfectly even without trained models!

When you first run it, the system uses **Demo Agents** that simulate different driving behaviors. Each mode has intelligent biased random actions:

- **Aggressive:** Frequently accelerates
- **Careful:** Maintains safe distance
- **Smooth:** Avoids sudden movements
- **Efficient:** Balanced approach

You can train your own models later:

```bash
python src/train.py --style aggressive --timesteps 500000
```

---

## 🔧 Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### "OpenAI API key not found"
Edit `.env` file and add your API key. System works in fallback mode without it.

### Port already in use
Edit `launch_ui.py` and change `server_port=7860` to a different port.

### Environment not rendering
```bash
pip install --upgrade highway-env pygame
```

---

## 📚 More Info

- **Full Setup Guide:** See `SETUP_GUIDE.md`
- **Technical Docs:** See `UI_README.md`
- **Test System:** Run `python3 test_system.py`

---

## 💡 Tips

1. Start with **Careful** mode (default) to see safe driving
2. Try different natural language phrases to test AI understanding
3. Watch the reward weights change when you switch modes
4. The simulation runs at 10 FPS for smooth performance

---

**Enjoy your AI-powered driving experience! 🚗💨**

