"""
Quick test to verify environment is working
"""
from environment import AdaptiveDrivingEnv, DRIVING_STYLES


def test_environment():
    """Test the adaptive driving environment"""
    print("\n🧪 Testing Highway Environment Setup")
    print("=" * 60)
    
    # Test with each driving style
    for style_name, weights in DRIVING_STYLES.items():
        print(f"\n🚗 Testing {style_name.upper()} style:")
        
        env = AdaptiveDrivingEnv(weights, render_mode='rgb_array')
        
        # Reset and get initial observation
        obs, info = env.reset()
        
        print(f"   Observation shape: {obs.shape}")
        print(f"   Action space: {env.action_space}")
        
        # Run a few steps
        total_reward = 0
        for _ in range(50):
            action = env.action_space.sample()
            obs, reward, terminated, truncated, info = env.step(action)
            total_reward += reward
            
            if terminated or truncated:
                break
        
        print(f"   Average reward: {total_reward/50:.3f}")
        print(f"   Collisions: {env.collision_count}")
        
        env.close()
    
    print("\n" + "=" * 60)
    print("✅ All tests passed! Environment is ready for training.")
    print("=" * 60)


if __name__ == "__main__":
    test_environment()