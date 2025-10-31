# 🚗💬 Drive by Words

> **AI-Powered Conversational Autonomous Driving with Reinforcement Learning**

Control your autonomous vehicle's driving style through natural conversations with an AI co-driver powered by OpenAI GPT-4!

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-green.svg)](https://openai.com/)
[![Gradio](https://img.shields.io/badge/UI-Gradio-orange.svg)](https://gradio.app/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Drive by Words Demo](https://img.shields.io/badge/Status-Active-success)

---

## 🌟 Overview

**Drive by Words** is an innovative project that combines:
- 🧠 **Reinforcement Learning** (PPO) for autonomous driving
- 🤖 **Conversational AI** (GPT-4) for natural language control
- 🎨 **Modern Web UI** (Gradio) for beautiful visualization
- 🚗 **Highway Environment** for realistic driving simulation

Simply tell your AI co-driver how you want to drive, and watch as it adapts the vehicle's behavior in real-time!

---

## ✨ Key Features

### 🗣️ Natural Language Control
- Talk to your car like you would to a human driver
- No buttons or sliders needed - just conversation
- AI understands intent and adjusts driving style automatically

### 🎮 Three Driving Modes
- 🔴 **Aggressive** - Speed-focused, risk-taking (70% speed priority)
- 🟢 **Careful** - Safety-first, defensive driving (60% safety priority)
- ⚡ **Efficient** - Balanced, optimized fuel consumption (40% efficiency priority)

### 🎨 Beautiful Modern UI
- Split-screen layout with live environment and chat
- Real-time statistics and reward visualization
- Smooth animations and professional design
- Purple-blue gradient theme

### 🧠 Trained RL Models
- PPO (Proximal Policy Optimization) agents
- Custom reward shaping for each driving style
- Highway-env based simulation
- Seamless model switching

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- OpenAI API key (optional but recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/drive-by-words.git
cd drive-by-words

# Install dependencies using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### Setup

1. **Set up OpenAI API Key** (optional but recommended):
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=sk-proj-xxxxx
   ```

2. **Launch the UI**:
   ```bash
   uv run python launch_ui.py
   # or
   python3 launch_ui.py
   ```

3. **Open your browser**:
   - Navigate to http://127.0.0.1:7870
   - Click **▶️ Start** to begin simulation
   - Start chatting with your AI co-driver!

---

## 💬 Usage Examples

### Example Conversations

**Speed Up:**
```
👤 User: "Let's go faster, we're running late!"
🤖 AI: "You got it! 🏎️ Switching to aggressive mode - hold on tight!"
```

**Safety First:**
```
👤 User: "There's a lot of traffic, be careful"
🤖 AI: "No problem! 🛡️ Going careful mode. Safety first!"
```

**Optimize Efficiency:**
```
👤 User: "What's the most efficient way to drive?"
🤖 AI: "Smart thinking! ⚡ Efficient mode on - optimizing every mile."
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          Gradio Web Interface               │
│     (Beautiful Split-Screen UI)             │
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
│ Trained PPO  │←─┤ Mode Manager │
│ Models       │  │ (3 modes)    │
└──────────────┘  └──────────────┘
```

---

## 📁 Project Structure

```
drive-by-words/
├── src/
│   ├── modern_ui.py          # Main Gradio UI
│   ├── chatbot_driver.py     # OpenAI chatbot integration
│   ├── demo_agent.py         # Model manager & fallback agents
│   ├── environment.py        # Custom highway environment
│   ├── train.py              # PPO training scripts
│   └── evaluate.py           # Model evaluation
│
├── launch_ui.py              # Quick launch script
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project configuration
├── .env                      # Environment variables (API keys)
│
└── docs/
    ├── QUICKSTART.md         # 3-step quick start
    ├── SETUP_GUIDE.md        # Detailed setup
    ├── MODELS_INTEGRATED.md  # Model integration guide
    └── CHEAT_SHEET.md        # Quick reference
```

---

## 🎓 Technical Details

### Reinforcement Learning
- **Algorithm:** PPO (Proximal Policy Optimization)
- **Library:** Stable-Baselines3
- **Environment:** highway-env (OpenAI Gym)
- **Observation:** Vehicle kinematics + surrounding traffic
- **Actions:** Lane changes, acceleration, braking

### Reward Components
Each driving mode optimizes different reward weights:

| Component | Aggressive | Careful | Efficient |
|-----------|------------|---------|-----------|
| Speed     | 70%        | 10%     | 20%       |
| Safety    | 10%        | 60%     | 20%       |
| Smoothness| 10%        | 20%     | 20%       |
| Efficiency| 10%        | 10%     | 40%       |

### AI Chatbot
- **Model:** GPT-4o-mini (OpenAI)
- **Intent Detection:** Keyword matching + AI understanding
- **Personality:** Friendly co-driver with conversational tone
- **Fallback:** Predefined responses if API unavailable

---

## 🎮 Training Your Own Models

```bash
# Train a specific driving mode
python src/train.py --style aggressive --timesteps 500000
python src/train.py --style careful --timesteps 500000
python src/train.py --style efficient --timesteps 500000

# Models are saved to ./models/{style}/
# UI automatically detects and loads trained models
```

**Training Time:** ~1-2 hours per mode (500k steps)

---

## 🐛 Troubleshooting

### UI Won't Start?
```bash
# Make sure all dependencies are installed
uv sync
# or
pip install -r requirements.txt
```

### Environment Not Loading?
- Click the **▶️ Start** button (lazy loading)
- First load takes 10-20 seconds (normal)
- Check terminal for error messages

### Chat Not Working?
- Add OpenAI API key to `.env` file
- System works in fallback mode without it
- Check API credits at platform.openai.com

### Port Already in Use?
- Edit `launch_ui.py` and change `server_port=7870` to another port

---

## 📊 Performance

- **UI Startup:** 2-3 seconds ⚡
- **Environment Load:** 10-20 seconds (first time)
- **Chat Latency:** ~1-2 seconds (OpenAI API)
- **Simulation:** 10 FPS (adjustable)
- **Memory Usage:** ~500MB
- **API Cost:** ~$0.01 per conversation

---

## 🎯 Use Cases

- 🎓 **Education:** Teaching RL and conversational AI
- 🔬 **Research:** Multi-objective optimization in RL
- 🎮 **Demo:** Showcasing AI capabilities
- 🚗 **Prototyping:** Testing driving behaviors

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `python3 test_system.py`
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

**Built with amazing open-source tools:**
- [Gradio](https://gradio.app/) - Beautiful web interfaces
- [OpenAI](https://openai.com/) - GPT-4 API
- [highway-env](https://highway-env.farama.org/) - Driving simulation
- [Stable-Baselines3](https://stable-baselines3.readthedocs.io/) - RL algorithms
- [PyTorch](https://pytorch.org/) - Deep learning framework

---

## 📞 Contact

- **Author:** Deep Patel
- **Institution:** University of Technology Sydney (UTS)
- **Course:** Reinforcement Learning (Sem 4)
- **GitHub:** [@yourusername](https://github.com/yourusername)

---

## ⭐ Star This Repo!

If you find this project helpful, please give it a star! ⭐

---

<div align="center">

**🚗 Drive by Words - Where AI Meets Autonomous Driving 🗣️**

[Get Started](QUICKSTART.md) • [Documentation](SETUP_GUIDE.md) • [Report Bug](https://github.com/yourusername/drive-by-words/issues)

Made with ❤️ using Python, Gradio, OpenAI & Reinforcement Learning

</div>
