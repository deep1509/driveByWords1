#!/usr/bin/env python3
"""
Quick training script for the Drive by Words model.
This creates lightweight trained models for testing purposes.
For full training, use src/train.py
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from train import train_driving_style

if __name__ == "__main__":
    print("=" * 70)
    print("QUICK TRAINING MODE - ALL DRIVING STYLES")
    print("=" * 70)
    print("\nThis will train basic models for all 4 styles with 50,000 timesteps each")
    print("Estimated time: ~30-45 minutes total")
    print("\nFor better results, run full training:")
    print("  python src/train.py --style careful --timesteps 2000000")
    print("\n" + "=" * 70 + "\n")
    
    styles = ['careful', 'aggressive', 'smooth', 'efficient']
    
    for i, style in enumerate(styles, 1):
        print(f"\n{'=' * 70}")
        print(f"Training style {i}/4: {style.upper()}")
        print(f"{'=' * 70}\n")
        
        try:
            model = train_driving_style(
                style_name=style,
                total_timesteps=50_000,
                save_freq=25_000,
                eval_freq=10_000
            )
            print(f"\n✅ {style.capitalize()} style trained successfully!")
        except KeyboardInterrupt:
            print(f"\n⚠️  Training interrupted. Partial models have been saved.")
            break
        except Exception as e:
            print(f"\n❌ Error training {style}: {e}")
            continue
    
    print("\n" + "=" * 70)
    print("✅ QUICK TRAINING COMPLETE!")
    print("=" * 70)
    print("\nYou can now run the UI:")
    print("  python src/ui.py")
    print("\nTo evaluate the trained models:")
    print("  python src/evaluate.py --style careful --episodes 20")
    print("=" * 70)


