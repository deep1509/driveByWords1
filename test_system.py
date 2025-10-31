#!/usr/bin/env python3
"""
System test script - Verify all components work correctly
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import gymnasium
        print("  ✅ gymnasium")
    except ImportError:
        print("  ❌ gymnasium - Run: pip install gymnasium")
        return False
    
    try:
        import highway_env
        print("  ✅ highway_env")
    except ImportError:
        print("  ❌ highway_env - Run: pip install highway-env")
        return False
    
    try:
        import gradio
        print("  ✅ gradio")
    except ImportError:
        print("  ❌ gradio - Run: pip install gradio")
        return False
    
    try:
        import openai
        print("  ✅ openai")
    except ImportError:
        print("  ❌ openai - Run: pip install openai")
        return False
    
    try:
        from dotenv import load_dotenv
        print("  ✅ python-dotenv")
    except ImportError:
        print("  ❌ python-dotenv - Run: pip install python-dotenv")
        return False
    
    try:
        import numpy
        print("  ✅ numpy")
    except ImportError:
        print("  ❌ numpy - Run: pip install numpy")
        return False
    
    try:
        from PIL import Image
        print("  ✅ pillow")
    except ImportError:
        print("  ❌ pillow - Run: pip install pillow")
        return False
    
    try:
        from stable_baselines3 import PPO
        print("  ✅ stable-baselines3")
    except ImportError:
        print("  ❌ stable-baselines3 - Run: pip install stable-baselines3")
        return False
    
    return True


def test_environment():
    """Test environment creation"""
    print("\n🧪 Testing environment...")
    
    try:
        from environment import AdaptiveDrivingEnv, DRIVING_STYLES
        
        # Create test environment
        env = AdaptiveDrivingEnv(DRIVING_STYLES['careful'], render_mode='rgb_array')
        obs, info = env.reset()
        
        print(f"  ✅ Environment created")
        print(f"  ✅ Observation shape: {obs.shape}")
        print(f"  ✅ Action space: {env.action_space}")
        
        # Test rendering
        rgb_array = env.render()
        if rgb_array is not None:
            print(f"  ✅ Rendering works (shape: {rgb_array.shape})")
        else:
            print(f"  ⚠️  Rendering returned None (may work in UI)")
        
        env.close()
        return True
        
    except Exception as e:
        print(f"  ❌ Environment test failed: {e}")
        return False


def test_chatbot():
    """Test chatbot functionality"""
    print("\n🧪 Testing chatbot...")
    
    try:
        from chatbot_driver import ChatbotDriver
        
        chatbot = ChatbotDriver()
        print("  ✅ Chatbot created")
        
        # Test mode detection
        test_messages = [
            ("Let's go faster!", "aggressive"),
            ("Drive carefully", "careful"),
            ("Make it smooth", "smooth"),
            ("Be efficient", "efficient"),
        ]
        
        detection_passed = True
        for msg, expected_mode in test_messages:
            detected_mode, confidence = chatbot.detect_mode_from_text(msg)
            if detected_mode == expected_mode:
                print(f"  ✅ Detected '{expected_mode}' from '{msg}'")
            else:
                print(f"  ⚠️  Expected '{expected_mode}' but got '{detected_mode}' from '{msg}'")
                detection_passed = False
        
        # Test chat
        result = chatbot.chat("Let's drive faster!")
        print(f"  ✅ Chat response: {result['response'][:50]}...")
        
        if result['mode_changed']:
            print(f"  ✅ Mode changed to: {result['new_mode']}")
        
        return detection_passed
        
    except Exception as e:
        print(f"  ❌ Chatbot test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_demo_agent():
    """Test demo agent"""
    print("\n🧪 Testing demo agent...")
    
    try:
        from demo_agent import DemoAgent, ModelManager
        from environment import AdaptiveDrivingEnv, DRIVING_STYLES
        
        # Create environment
        env = AdaptiveDrivingEnv(DRIVING_STYLES['aggressive'])
        
        # Create demo agent
        agent = DemoAgent(env.action_space)
        print("  ✅ Demo agent created")
        
        # Test action prediction
        obs, _ = env.reset()
        action, _ = agent.predict(obs)
        print(f"  ✅ Action prediction works: {action}")
        
        # Test mode switching
        agent.set_mode('careful')
        print("  ✅ Mode switching works")
        
        # Test model manager
        manager = ModelManager()
        model = manager.get_model('aggressive')
        print(f"  ✅ Model manager works (using {'demo' if manager.is_demo('aggressive') else 'trained'})")
        
        env.close()
        return True
        
    except Exception as e:
        print(f"  ❌ Demo agent test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_openai_api():
    """Test OpenAI API connection"""
    print("\n🧪 Testing OpenAI API...")
    
    try:
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        api_key = os.getenv('OPENAI_API_KEY')
        
        if not api_key or api_key == 'your_openai_api_key_here':
            print("  ⚠️  OpenAI API key not configured in .env file")
            print("     Chatbot will work in fallback mode with predefined responses")
            return True
        
        print("  ✅ OpenAI API key found in .env file")
        
        # Try a simple API call
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": "Say 'test successful'"}],
                max_tokens=10
            )
            
            print("  ✅ OpenAI API connection successful!")
            print(f"     Response: {response.choices[0].message.content}")
            return True
            
        except Exception as e:
            print(f"  ⚠️  OpenAI API connection failed: {e}")
            print("     Chatbot will work in fallback mode")
            return True
        
    except Exception as e:
        print(f"  ❌ OpenAI test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🚗  DRIVE BY WORDS - SYSTEM TEST")
    print("=" * 60)
    print()
    
    results = {
        "Imports": test_imports(),
        "Environment": test_environment(),
        "Chatbot": test_chatbot(),
        "Demo Agent": test_demo_agent(),
        "OpenAI API": test_openai_api(),
    }
    
    print("\n" + "=" * 60)
    print("📊  TEST SUMMARY")
    print("=" * 60)
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:20s}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉  ALL TESTS PASSED!")
        print("\nYou're ready to launch the UI:")
        print("  python launch_ui.py")
    else:
        print("⚠️  SOME TESTS FAILED")
        print("\nPlease fix the issues above before launching the UI.")
        print("Run: pip install -r requirements.txt")
    print("=" * 60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

