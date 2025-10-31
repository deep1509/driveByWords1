# 🚗 Drive by Words - Quick Reference Cheat Sheet

## ⚡ Quick Commands

```bash
# Install everything
pip install -r requirements.txt

# Launch UI
python3 launch_ui.py

# Test system
python3 test_system.py

# Train a model
python src/train.py --style aggressive --timesteps 500000
```

---

## 💬 Chat Commands

### Speed Up (Aggressive 🔴)
- "Let's go faster!"
- "Speed up!"
- "Drive aggressively"
- "We're late, hurry!"

### Be Safe (Careful 🟢)
- "Be careful"
- "Drive safely"
- "Slow down"
- "Watch out for traffic"

### Comfort (Smooth 🔵)
- "Make it smooth"
- "Comfortable ride please"
- "No jerks"
- "Keep it steady"

### Save Fuel (Efficient 🟡)
- "Be efficient"
- "Save fuel"
- "Optimize route"
- "Economical driving"

---

## 🎯 Driving Modes

| Mode | Emoji | Priority | Speed | Safety | Smooth | Efficiency |
|------|-------|----------|-------|--------|--------|------------|
| Aggressive | 🔴 | Speed | 70% | 10% | 10% | 10% |
| Careful | 🟢 | Safety | 10% | 60% | 20% | 10% |
| Smooth | 🔵 | Comfort | 20% | 20% | 50% | 10% |
| Efficient | 🟡 | Balance | 20% | 20% | 20% | 40% |

---

## 📁 Important Files

```
src/
├── modern_ui.py          # Main UI (launch here)
├── chatbot_driver.py     # AI chatbot logic
├── demo_agent.py         # Demo agents
├── environment.py        # Highway environment
└── train.py              # Model training

Root/
├── launch_ui.py          # Quick launcher
├── test_system.py        # Run tests
├── requirements.txt      # Install deps
├── .env                  # Add API key here
└── QUICKSTART.md         # Start here!
```

---

## 🔧 Setup Steps

1. **Install:**
   ```bash
   pip install -r requirements.txt
   ```

2. **API Key:**
   - Edit `.env` file
   - Add: `OPENAI_API_KEY=sk-...`
   - Get from: https://platform.openai.com/api-keys

3. **Launch:**
   ```bash
   python3 launch_ui.py
   ```

4. **Open:**
   http://127.0.0.1:7860

---

## 🐛 Common Fixes

```bash
# Missing packages
pip install -r requirements.txt

# Upgrade specific package
pip install --upgrade highway-env

# Use different port
# Edit launch_ui.py: server_port=7861

# Check Python version (need 3.9+)
python3 --version
```

---

## 🎨 UI Layout

```
┌──────────────────────┬──────────────────┐
│  Environment (60%)   │  Stats (40%)     │
│  [Highway View]      │  - Mode          │
│                      │  - Rewards       │
│  Controls:           │  - Steps         │
│  ▶️ Start            │  - Distance      │
│  ⏸️ Pause            │                  │
│  🔄 Reset            │  Chat:           │
│                      │  [AI Interface]  │
└──────────────────────┴──────────────────┘
```

---

## 📊 Training Commands

```bash
# Quick train (100k steps, ~10 min)
python src/train.py --style aggressive --timesteps 100000

# Full train (500k steps, ~1 hour)
python src/train.py --style careful --timesteps 500000

# Long train (1M steps, ~2 hours)
python src/train.py --style smooth --timesteps 1000000

# Custom config
python src/train.py --style efficient --timesteps 500000 --log-interval 10
```

---

## 🧪 Testing

```bash
# Full system test
python3 test_system.py

# Test individual components
python src/chatbot_driver.py    # Chatbot
python src/demo_agent.py        # Demo agents
python src/environment.py       # Environment
```

---

## 🚀 Launch Options

```bash
# Standard launch
python3 launch_ui.py

# From src directory
cd src && python3 modern_ui.py

# With auto-install script
./install_and_launch.sh

# Direct Python
python3 -m src.modern_ui
```

---

## 🔑 Environment Variables (.env)

```bash
# Required for full chatbot
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx

# Optional (has defaults)
GRADIO_SERVER_PORT=7860
GRADIO_SERVER_NAME=127.0.0.1
```

---

## 📚 Documentation Quick Links

| Doc | Purpose |
|-----|---------|
| QUICKSTART.md | Start here (3 steps) |
| SETUP_GUIDE.md | Detailed setup |
| UI_README.md | Technical details |
| PROJECT_SUMMARY.md | Full overview |
| VISUAL_GUIDE.md | UI design |
| IMPLEMENTATION_COMPLETE.md | Status report |

---

## 💡 Pro Tips

1. **No API Key?** System works in fallback mode
2. **No Models?** Demo agents work perfectly
3. **Training?** Can demo while models train
4. **Slow?** Reduce FPS in modern_ui.py
5. **Port busy?** Change in launch_ui.py

---

## 🎯 Demo Script (30 seconds)

1. Launch: `python3 launch_ui.py`
2. Click **▶️ Start**
3. Type: "Let's go faster!"
4. Show mode change to 🔴 Aggressive
5. Type: "Be careful now"
6. Show mode change to 🟢 Careful
7. Explain: "AI understands natural language!"

---

## 📞 Keyboard Shortcuts (in UI)

- `Enter` - Send chat message
- `Ctrl+C` - Stop server (in terminal)
- Browser `F5` - Refresh UI
- Browser `F11` - Fullscreen

---

## 🏆 Success Checklist

- [ ] Dependencies installed
- [ ] OpenAI key in .env
- [ ] Test system passes
- [ ] UI launches successfully
- [ ] Can chat with AI
- [ ] Modes switch correctly
- [ ] Environment renders

If all checked → **You're ready! 🎉**

---

## ⚠️ Troubleshooting Quick Reference

| Problem | Solution |
|---------|----------|
| Module not found | `pip install -r requirements.txt` |
| API key error | Edit `.env` file (still works without) |
| Port in use | Change port in `launch_ui.py` |
| No rendering | `pip install --upgrade pygame` |
| Slow UI | Reduce FPS (change `time.sleep` value) |
| Can't train | Check `stable-baselines3` installed |

---

## 🎨 Color Codes (for customization)

```python
# In modern_ui.py, custom_css:
--primary-color: #6366f1     # Blue
--secondary-color: #8b5cf6   # Purple
--success-color: #10b981     # Green
--danger-color: #ef4444      # Red
--warning-color: #f59e0b     # Yellow
```

---

## 🔢 Key Numbers

- **FPS:** 10 (adjustable)
- **Chat latency:** 1-2s
- **Memory:** ~500MB
- **Training time:** 1-2h per mode
- **API cost:** $0.01 per chat
- **Python version:** 3.9+

---

## 📱 Browser Compatibility

✅ Chrome/Edge (Chromium)  
✅ Firefox  
✅ Safari  
⚠️ IE (not supported)  

---

## 🚀 One-Line Launch

```bash
pip install -r requirements.txt && python3 launch_ui.py
```

---

## 🎓 Quick Learn

**5-Minute Understand:**
1. Read: `QUICKSTART.md`
2. Run: `python3 launch_ui.py`
3. Try: Chat commands above
4. Done! You understand the system

**30-Minute Deep Dive:**
1. Read: `SETUP_GUIDE.md`
2. Read: `UI_README.md`
3. Test: `python3 test_system.py`
4. Explore: `src/` files
5. Done! You can modify anything

---

## 💾 File Sizes (approximate)

```
modern_ui.py          ~15 KB
chatbot_driver.py     ~9 KB
demo_agent.py         ~8 KB
requirements.txt      ~1 KB
All docs              ~150 KB
Trained model         ~5 MB each
```

---

## 🌟 Feature Toggle

In `modern_ui.py` or `launch_ui.py`:

```python
# Enable public sharing
ui.launch(share=True)

# Change port
ui.launch(server_port=8080)

# Auto-open browser
ui.launch(inbrowser=True)

# Debug mode
ui.launch(debug=True)
```

---

## 🎯 Goals Reference

**For Demo:** Use demo agents (works now!)  
**For Training:** Use trained models (1-2h)  
**For Development:** Modify `src/` files  
**For Production:** Deploy to HF Spaces  

---

<div align="center">

**🚗 Keep this cheat sheet handy! 📋**

*Everything you need on one page*

</div>

