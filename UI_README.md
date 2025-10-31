# 🚗💬 Drive by Words - Modern UI Documentation

## Overview

**Drive by Words** is an AI-powered conversational driving interface that combines:
- 🎮 Real-time highway-env visualization
- 🤖 OpenAI-powered conversational AI co-driver
- 🚘 Multiple intelligent driving modes
- 🎨 Beautiful modern UI built with Gradio

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up your OpenAI API key in .env file
# (See .env.example for template)

# 3. Launch the UI
python launch_ui.py
```

The UI will open automatically in your browser at `http://127.0.0.1:7860`

## Features

### 🎯 Core Functionality

1. **Split-Screen Interface**
   - **Left Panel (60%):** Live highway environment with autonomous agent
   - **Right Panel (40%):** AI chatbot + driving statistics

2. **Natural Language Control**
   - Talk to your AI co-driver in natural language
   - AI understands intent and changes driving modes automatically
   - Friendly, conversational responses

3. **Multiple Driving Modes**
   - 🔴 **Aggressive:** Fast, risk-taking (70% speed priority)
   - 🟢 **Careful:** Safe, defensive (60% safety priority)
   - 🔵 **Smooth:** Comfortable, steady (50% smoothness priority)
   - 🟡 **Efficient:** Optimized, balanced (40% efficiency priority)

4. **Demo Mode Support**
   - Works without trained models using intelligent random agents
   - Each mode has behavior-appropriate action biasing
   - Seamlessly switches to trained models when available

### 🎨 UI Highlights

- **Modern Design:** Gradient backgrounds, smooth animations, card-based layout
- **Real-time Updates:** 10 FPS environment rendering
- **Responsive Stats:** Live tracking of rewards, distance, mode weights
- **Intuitive Controls:** Start/Pause/Reset buttons for simulation control
- **Chat History:** Full conversation tracking with the AI

## Architecture

### Component Overview

```
┌─────────────────────────────────────────────────────────┐
│                    Modern UI (Gradio)                    │
├──────────────────────┬──────────────────────────────────┤
│   Environment View   │        Chat Interface            │
│  (Highway Rendering) │    (OpenAI Chatbot)              │
│                      │                                   │
│   - Live simulation  │   - Natural language input       │
│   - Control buttons  │   - Mode detection               │
│   - Statistics       │   - Friendly responses           │
└──────────────────────┴──────────────────────────────────┘
           ↓                           ↓
    ┌──────────────┐          ┌──────────────┐
    │  Environment │          │   Chatbot    │
    │   (highway)  │          │   Driver     │
    └──────────────┘          └──────────────┘
           ↓                           ↓
    ┌──────────────┐          ┌──────────────┐
    │ Model/Agent  │←─────────│ Mode Manager │
    │ (PPO/Demo)   │          │              │
    └──────────────┘          └──────────────┘
```

### File Structure

```
src/
├── modern_ui.py          # Main UI implementation (Gradio)
├── chatbot_driver.py     # AI chatbot with OpenAI integration
├── demo_agent.py         # Demo agents & model manager
├── environment.py        # Highway environment wrapper
└── train.py             # Model training scripts

Supporting Files:
├── launch_ui.py         # Quick launch script
├── test_system.py       # Comprehensive system tests
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (API keys)
└── SETUP_GUIDE.md      # Detailed setup instructions
```

## Conversation Examples

### Example 1: Speed Up
```
👤 User: "We need to get there fast, let's go!"
🤖 AI: "You got it! 🏎️ Switching to aggressive mode - hold on tight!"
```
*Mode changes to Aggressive*

### Example 2: Safety First
```
👤 User: "There's a lot of traffic, be careful"
🤖 AI: "No problem! 🛡️ Going careful mode. Safety first - I'll keep plenty of distance."
```
*Mode changes to Careful*

### Example 3: Comfort Request
```
👤 User: "Make the ride smooth, I need to work"
🤖 AI: "Smooth sailing ahead! 😎 I'll avoid any jerky movements so you can focus."
```
*Mode changes to Smooth*

### Example 4: Efficiency
```
👤 User: "Let's save some fuel"
🤖 AI: "Smart thinking! ⚡ Efficient mode on - optimizing every mile."
```
*Mode changes to Efficient*

## Technical Details

### AI Chatbot System

**Model:** GPT-4o-mini (OpenAI)
**Cost:** ~$0.01 per typical conversation
**Fallback:** Predefined responses if API unavailable

**Key Features:**
- Intent detection via keyword matching + AI understanding
- Context-aware responses based on current mode
- Conversation history tracking (last 6 messages)
- Temperature: 0.8 (creative but consistent)

### Demo Agent System

When trained models aren't available, the system uses **biased random agents**:

| Mode       | Action Distribution (LANE_LEFT, IDLE, LANE_RIGHT, FASTER, SLOWER) |
|------------|-------------------------------------------------------------------|
| Aggressive | [0.1, 0.2, 0.1, **0.5**, 0.1] - Prefers acceleration               |
| Careful    | [0.05, **0.5**, 0.05, 0.1, 0.3] - Prefers safe, steady driving    |
| Smooth     | [0.1, **0.6**, 0.1, 0.1, 0.1] - Avoids lane changes               |
| Efficient  | [0.15, 0.4, 0.15, 0.2, 0.1] - Balanced approach                   |

### Environment Details

**Base:** `highway-env` (OpenAI Gym/Gymnasium)
**Observation:** Vehicle kinematics + surrounding traffic
**Action Space:** Discrete (5 actions: lane changes, acceleration)
**Reward Components:**
1. Speed: Distance from target speed (30 m/s)
2. Safety: Collision penalties + proximity warnings
3. Smoothness: Action change penalties
4. Efficiency: Lane keeping + fuel optimization

### Performance

- **Rendering:** 10 FPS (adjustable)
- **API Latency:** ~1-2s for chatbot responses
- **Memory:** ~500MB for environment + models
- **CPU:** Moderate (single-threaded simulation)

## Development

### Adding New Driving Modes

1. **Define mode in `environment.py`:**
```python
DRIVING_STYLES['my_mode'] = {
    'speed': 0.3,
    'safety': 0.3,
    'smoothness': 0.2,
    'efficiency': 0.2
}
```

2. **Add keywords in `chatbot_driver.py`:**
```python
DRIVING_MODES['my_mode'] = {
    'keywords': ['keyword1', 'keyword2'],
    'emoji': '🎯',
    'description': 'My custom mode description'
}
```

3. **Add demo agent bias in `demo_agent.py`:**
```python
self.mode_biases['my_mode'] = {
    'weights': [0.2, 0.2, 0.2, 0.2, 0.2]  # Action distribution
}
```

### Customizing UI

Edit `custom_css` in `modern_ui.py` to change:
- Colors and gradients
- Font styles and sizes
- Animation effects
- Component layouts

### Training Models

```bash
# Train for a specific mode
python src/train.py --style aggressive --timesteps 500000

# Models are automatically detected and loaded by the UI
```

## Testing

```bash
# Run comprehensive system tests
python test_system.py

# Test individual components
python src/chatbot_driver.py    # Test chatbot
python src/demo_agent.py        # Test demo agents
python src/environment.py       # Test environment
```

## Deployment

### Local Deployment
```bash
python launch_ui.py
```

### Public Sharing (Gradio)
```python
# In launch_ui.py or modern_ui.py
ui.launch(
    share=True,  # Creates public URL
    server_port=7860
)
```

### Production Deployment
Consider using:
- **Hugging Face Spaces:** Free Gradio hosting
- **Docker:** Container-based deployment
- **Cloud:** AWS/GCP/Azure with reverse proxy

## Troubleshooting

### Common Issues

**1. Environment not rendering**
```bash
pip install --upgrade highway-env pygame
```

**2. OpenAI API errors**
- Check API key in `.env` file
- Verify API credits at platform.openai.com
- System works in fallback mode without API

**3. Slow performance**
- Reduce FPS in `modern_ui.py` (change `time.sleep(0.1)` to higher value)
- Close other applications
- Use lighter model (switch to demo agents)

**4. Port already in use**
```python
# Change port in launch script
ui.launch(server_port=7861)  # Use different port
```

## Future Enhancements

Potential improvements:
- [ ] Voice input/output for chatbot
- [ ] Multiple environment types (urban, rural, etc.)
- [ ] Real-time traffic scenarios
- [ ] Multi-agent interactions
- [ ] Mobile-responsive design
- [ ] Replay/recording functionality
- [ ] Performance analytics dashboard

## Contributing

To contribute:
1. Test your changes with `python test_system.py`
2. Follow the existing code style
3. Update documentation as needed
4. Test both demo mode and trained model mode

## License & Credits

**Built with:**
- 🎨 Gradio (UI framework)
- 🤖 OpenAI GPT-4 (Conversational AI)
- 🚗 highway-env (Driving simulation)
- 🧠 Stable-Baselines3 (RL algorithms)

---

**Enjoy your AI-powered driving experience! 🚗💨**

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)

