# 🚗💬 Drive by Words

**AI-Powered Conversational Autonomous Driving with Reinforcement Learning**

> Control your autonomous vehicle's driving style through natural conversations with an AI co-driver!

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-green.svg)](https://openai.com/)
[![Gradio](https://img.shields.io/badge/UI-Gradio-orange.svg)](https://gradio.app/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 🌟 Overview

**Drive by Words** combines state-of-the-art reinforcement learning with conversational AI to create an intuitive, voice-controlled autonomous driving experience. Simply tell your AI co-driver how you want to drive, and watch as it adapts in real-time!

### Key Features

✨ **Natural Language Control** - Talk to your car like a friend  
🎨 **Beautiful Modern UI** - Stunning split-screen interface  
🧠 **4 Driving Modes** - Aggressive, Careful, Smooth, Efficient  
🤖 **AI Co-Driver** - Powered by OpenAI GPT-4  
🎮 **Demo Mode** - Works immediately without trained models  
📊 **Real-Time Visualization** - See your agent drive in real-time  

---

## 🚀 Quick Start

### Installation (3 Steps)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up OpenAI API key in .env file
# (Copy .env.example to .env and add your key)

# 3. Launch the UI
python3 launch_ui.py
```

That's it! The UI will open at `http://127.0.0.1:7860` 🎉

### Alternative: One-Command Install

```bash
chmod +x install_and_launch.sh
./install_and_launch.sh
```

---

## 💬 How to Use

### Talk to Your AI Co-Driver

Just chat naturally! The AI understands what you mean:

**🏎️ Want to go fast?**
- "Let's go faster!"
- "We're running late, speed up"
- "Drive more aggressively"

**🛡️ Need to be safe?**
- "Be careful, lots of traffic"
- "Drive safely please"
- "Slow down and watch out"

**😎 Want comfort?**
- "Make it smooth"
- "I want a comfortable ride"
- "No jerky movements please"

**⚡ Want efficiency?**
- "Let's save some fuel"
- "What's the most efficient way?"
- "Drive economically"

---

## 🎯 Driving Modes

### 🔴 Aggressive Mode
**Priority:** Speed (70%)  
**Behavior:** Fast acceleration, calculated risks  
**Use case:** When you need to reach your destination quickly

### 🟢 Careful Mode (Default)
**Priority:** Safety (60%)  
**Behavior:** Defensive driving, safe distances  
**Use case:** Heavy traffic, bad weather, prioritizing safety

### 🔵 Smooth Mode
**Priority:** Comfort (50%)  
**Behavior:** Minimal lane changes, gradual movements  
**Use case:** Passenger comfort, long highway drives

### 🟡 Efficient Mode
**Priority:** Efficiency (40%)  
**Behavior:** Optimized fuel consumption, smart routing  
**Use case:** Eco-friendly driving, saving fuel costs

---

## 🎨 Interface

```
┌─────────────────────────────────────────────────────────┐
│              🚗 Drive by Words 🗣️                       │
├──────────────────────┬──────────────────────────────────┤
│  🎮 Environment      │  📊 Driving Status               │
│  [Live Highway Sim]  │  Mode: 🟢 CAREFUL                │
│                      │  Reward: 150.23                  │
│  ▶️ Start  ⏸️ Pause  │  Steps: 1234                    │
│  🔄 Reset            │  Distance: 456.7m                │
│                      │  ⚙️ Reward Weights               │
│                      │  ──────────────────────────────  │
│                      │  💬 AI Co-Driver Chat            │
│                      │  [Conversation Interface]        │
└──────────────────────┴──────────────────────────────────┘
```

**Left Panel (60%):** Real-time highway environment  
**Right Panel (40%):** AI chatbot + statistics

---

## 🎪 Demo Mode

**Great news!** You don't need trained models to start using the system!

The UI includes **intelligent demo agents** that simulate different driving behaviors:

- 🔴 **Aggressive Demo:** Frequently accelerates, takes calculated risks
- 🟢 **Careful Demo:** Maintains safe distances, defensive driving
- 🔵 **Smooth Demo:** Avoids sudden movements, steady pace
- 🟡 **Efficient Demo:** Balanced approach, optimized actions

This means you can:
- ✅ Demo the complete system immediately
- ✅ Test all driving modes and chat features
- ✅ Present your project while models are training
- ✅ Seamlessly upgrade to trained models later

---

## 🏋️ Training Models

Want to use trained RL models instead of demo agents?

```bash
# Train a specific driving style (500k steps recommended)
python src/train.py --style aggressive --timesteps 500000
python src/train.py --style careful --timesteps 500000
python src/train.py --style smooth --timesteps 500000
python src/train.py --style efficient --timesteps 500000
```

Models are automatically detected and loaded by the UI!

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          Gradio Web Interface               │
│     (modern_ui.py - Beautiful UI)           │
└────────────┬────────────────────────────────┘
             │
    ┌────────┴────────┐
    ↓                 ↓
┌────────────┐  ┌─────────────────┐
│ Highway    │  │ AI Chatbot      │
│ Environment│  │ (OpenAI GPT-4)  │
└─────┬──────┘  └────────┬────────┘
      │                  │
      ↓                  ↓
┌──────────────┐  ┌──────────────┐
│ Model/Agent  │←─┤ Mode Manager │
│ (PPO/Demo)   │  │              │
└──────────────┘  └──────────────┘
```

**Components:**
- 🎨 **Modern UI** (`src/modern_ui.py`) - Gradio-based interface
- 🤖 **Chatbot Driver** (`src/chatbot_driver.py`) - OpenAI integration
- 🎮 **Demo Agent** (`src/demo_agent.py`) - Fallback agents
- 🛣️ **Environment** (`src/environment.py`) - Highway-env wrapper
- 🧠 **Training** (`src/train.py`) - PPO model training

---

## 📁 Project Structure

```
drive-by-words/
├── src/
│   ├── modern_ui.py          # Main UI implementation
│   ├── chatbot_driver.py     # AI chatbot system
│   ├── demo_agent.py         # Demo agents & model manager
│   ├── environment.py        # Custom highway environment
│   ├── train.py              # Model training scripts
│   └── evaluate.py           # Model evaluation
│
├── models/                   # Trained models (auto-created)
│   ├── aggressive/
│   ├── careful/
│   ├── smooth/
│   └── efficient/
│
├── launch_ui.py             # Quick launch script
├── test_system.py           # System tests
├── requirements.txt         # Dependencies
├── .env                     # API keys (create from .env.example)
│
└── Documentation/
    ├── QUICKSTART.md        # 3-step quick start
    ├── SETUP_GUIDE.md       # Detailed setup
    ├── UI_README.md         # Technical docs
    ├── PROJECT_SUMMARY.md   # Complete overview
    └── VISUAL_GUIDE.md      # UI design guide
```

---

## 🔧 Requirements

### Core Dependencies
- Python 3.9+
- gymnasium (RL environments)
- highway-env (driving simulation)
- stable-baselines3 (PPO algorithm)
- torch (neural networks)

### UI & AI
- gradio (web interface)
- openai (GPT-4 API)
- python-dotenv (environment variables)

### Utilities
- numpy, matplotlib, pygame, pillow

See `requirements.txt` for complete list.

---

## 🧪 Testing

Run comprehensive system tests:

```bash
python3 test_system.py
```

Tests include:
- ✅ Package imports
- ✅ Environment creation
- ✅ Chatbot functionality
- ✅ Demo agent system
- ✅ OpenAI API connection

---

## 📊 Performance

- **UI Responsiveness:** 10 FPS rendering (adjustable)
- **Chat Latency:** ~1-2 seconds (OpenAI API)
- **Memory Usage:** ~500MB (environment + models)
- **Training Time:** 1-2 hours per mode (500k steps)
- **API Cost:** ~$0.01 per conversation (GPT-4o-mini)

---

## 🎓 Educational Value

This project demonstrates:

1. **Reinforcement Learning**
   - PPO algorithm implementation
   - Custom reward shaping
   - Multi-objective optimization

2. **AI Integration**
   - OpenAI API usage
   - Natural language understanding
   - Intent detection

3. **Software Engineering**
   - Modular architecture
   - Error handling & fallbacks
   - Testing & documentation

4. **UI/UX Design**
   - Modern web interfaces
   - Real-time visualization
   - User experience optimization

---

## 🌟 Highlights

### Technical Innovations
- **Conversational Control:** First-of-its-kind natural language driving interface
- **Adaptive Rewards:** Custom reward functions for different driving styles
- **Demo Mode:** Intelligent fallback system for immediate usability
- **Real-time Switching:** Dynamic mode changes during runtime

### User Experience
- **Intuitive:** Talk naturally, no commands to memorize
- **Visual:** Beautiful, colorful, modern design
- **Responsive:** Real-time feedback and updates
- **Flexible:** Works with or without trained models

---

## 🔮 Future Enhancements

Potential improvements:
- [ ] Voice input/output (speech recognition + TTS)
- [ ] Multiple environment types (urban, parking, rural)
- [ ] Multi-agent scenarios with other vehicles
- [ ] Mobile app version
- [ ] Real-world vehicle integration
- [ ] User preference learning over time
- [ ] Advanced analytics dashboard

---

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 3 steps
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed installation guide
- **[UI_README.md](UI_README.md)** - Technical documentation
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete overview
- **[VISUAL_GUIDE.md](VISUAL_GUIDE.md)** - UI design reference

---

## 🤝 Contributing

Contributions welcome! Please:
1. Run `python3 test_system.py` before submitting
2. Follow existing code style
3. Update documentation as needed
4. Test both demo and trained model modes

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

**Built with amazing open-source tools:**
- 🎨 [Gradio](https://gradio.app/) - Beautiful web interfaces
- 🤖 [OpenAI](https://openai.com/) - GPT-4 API
- 🚗 [highway-env](https://highway-env.farama.org/) - Driving simulation
- 🧠 [Stable-Baselines3](https://stable-baselines3.readthedocs.io/) - RL algorithms
- 🔥 [PyTorch](https://pytorch.org/) - Deep learning framework

---

## 📞 Support

- **Issues:** Open an issue on GitHub
- **Documentation:** See `/docs` directory
- **Testing:** Run `python3 test_system.py`

---

## 🎉 Ready to Drive!

```bash
# Install dependencies
pip install -r requirements.txt

# Set up OpenAI key in .env

# Launch!
python3 launch_ui.py
```

**Open your browser to http://127.0.0.1:7860 and start driving! 🚗💨**

---

<div align="center">

**🚗 Drive by Words - Where AI Meets Autonomous Driving 🗣️**

*Built with ❤️ for Reinforcement Learning*

[Get Started](QUICKSTART.md) • [Documentation](SETUP_GUIDE.md) • [Report Bug](https://github.com/yourusername/drive-by-words/issues)

</div>

