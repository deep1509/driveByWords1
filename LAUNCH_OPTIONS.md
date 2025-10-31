# 🚀 Launch Options - Choose Your Speed!

## Two Versions Available

### ⚡ **Quick Start UI** (RECOMMENDED FOR NOW)
**Launch in seconds!** - Perfect for demos and testing the chatbot

```bash
python3 quick_launch_ui.py
```

**Features:**
- ✅ Starts in 2-3 seconds
- ✅ Full AI chatbot functionality
- ✅ All 4 driving modes work
- ✅ Beautiful UI with mode indicators
- ✅ Chat interface fully functional
- ⚠️ Environment shows colored placeholders (not live simulation)

**Perfect for:**
- Testing the chatbot
- Demoing the conversational AI
- Showing mode switching
- Quick presentations

---

### 🎮 **Full Simulation UI** (For Later)
**Complete experience** - Real highway environment simulation

```bash
python3 launch_ui.py
```

**Features:**
- ✅ Everything from Quick Start, PLUS:
- ✅ Live highway-env simulation
- ✅ Real-time agent driving
- ✅ Demo agents or trained models
- ⚠️ Takes 30-60 seconds to load (heavy dependencies)

**Perfect for:**
- Final presentations
- After models are trained
- Full system demonstration

---

## 🎯 Recommendation

### **Right Now: Use Quick Start UI**

```bash
python3 quick_launch_ui.py
```

**Why?**
- ⚡ Starts instantly
- 🤖 AI chatbot works perfectly
- 🎨 Beautiful UI
- 💬 Full conversational features
- 🎪 Great for demos

### **Later: Use Full Simulation UI**

When you want the complete experience with real driving simulation:

```bash
python3 launch_ui.py
```

---

## 📊 Comparison

| Feature | Quick Start | Full Simulation |
|---------|-------------|-----------------|
| **Startup Time** | 2-3 seconds ⚡ | 30-60 seconds 🐢 |
| **AI Chatbot** | ✅ Full | ✅ Full |
| **Mode Switching** | ✅ Yes | ✅ Yes |
| **Beautiful UI** | ✅ Yes | ✅ Yes |
| **Live Highway Sim** | ❌ Placeholder | ✅ Real-time |
| **Agent Driving** | ❌ Not shown | ✅ Visible |
| **Memory Usage** | ~100MB | ~500MB |
| **Dependencies** | Light | Heavy (highway-env, pygame) |

---

## 🚀 Quick Start Instructions

### 1. Launch the Quick UI

```bash
python3 quick_launch_ui.py
```

### 2. Open Browser

Go to: **http://127.0.0.1:7860**

### 3. Try Chatting!

- **Type:** "Let's go faster!"
- **See:** Mode changes to 🔴 Aggressive
- **Type:** "Be careful"
- **See:** Mode changes to 🟢 Careful

---

## 💡 Pro Tips

### For Quick Demos
- Use `quick_launch_ui.py`
- Focus on the chatbot conversation
- Show mode switching
- Explain the colored frames represent different modes

### For Final Presentations
- Use `launch_ui.py`
- Start it 1 minute before presenting
- Show the live highway simulation
- Demonstrate trained models (if available)

### If Full UI is Slow
The full UI takes time because it:
1. Loads highway-env (OpenAI Gym environment)
2. Initializes pygame for rendering
3. Creates the environment wrapper
4. Loads models or demo agents

This is normal! The quick version skips all that.

---

## 🔧 Troubleshooting

### Quick UI Not Starting?
```bash
# Check if port is in use
lsof -i:7860

# Kill existing process
lsof -ti:7860 | xargs kill -9

# Try again
python3 quick_launch_ui.py
```

### Full UI Too Slow?
```bash
# Use quick version instead
python3 quick_launch_ui.py

# OR install/update dependencies
uv sync
```

---

## 📝 Summary

**For most uses, especially demos:** → `quick_launch_ui.py`  
**For full experience:** → `launch_ui.py`

Both have the same beautiful UI and AI chatbot!

---

## 🎉 Ready to Go!

The quick start UI should be running now at:

### **http://127.0.0.1:7860**

Open it in your browser and start chatting! 🚗💨


