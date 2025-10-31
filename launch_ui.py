#!/usr/bin/env python3
"""
Launch script for DriveByWords Modern UI
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from modern_ui import DriveByWordsUI


def main():
    """Main entry point"""
    print("=" * 60)
    print("🚗  DRIVE BY WORDS - AI Conversational Driving  🗣️")
    print("=" * 60)
    print()
    print("✨ Features:")
    print("   • Real-time highway environment visualization")
    print("   • AI-powered conversational co-driver")
    print("   • Multiple driving modes (Aggressive, Careful, Smooth, Efficient)")
    print("   • Natural language control")
    print()
    print("💡 Try saying things like:")
    print("   • 'Let's go faster!'")
    print("   • 'Drive carefully, there's traffic'")
    print("   • 'Make it smooth'")
    print("   • 'What's the most efficient way?'")
    print()
    print("=" * 60)
    print()
    
    # Create and launch UI
    ui = DriveByWordsUI()
    
    try:
        ui.launch(
            share=False,  # Set to True to create public link
            server_name="127.0.0.1",
            server_port=7870,
            show_error=True,
            inbrowser=True  # Automatically open browser
        )
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down gracefully...")
        if ui.env is not None:
            ui.env.close()
        sys.exit(0)


if __name__ == "__main__":
    main()

