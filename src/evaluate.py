"""
Evaluate trained models
"""
import argparse
import numpy as np
from stable_baselines3 import PPO
from environment import AdaptiveDrivingEnv, DRIVING_STYLES


def evaluate_model(style_name, n_episodes=20, render=False):
    """
    Evaluate a trained model.
    
    Args:
        style_name: Which style to evaluate
        n_episodes: Number of episodes to run
        render: Whether to render (slow)
    """
    print("\n" + "=" * 70)
    print(f"📊 EVALUATING {style_name.upper()} MODEL")
    print("=" * 70)
    
    # Load model
    model_path = f'models/{style_name}/best/best_model.zip'
    print(f"\nLoading model from: {model_path}")
    
    try:
        model = PPO.load(model_path)
        print("✅ Model loaded successfully")
    except FileNotFoundError:
        print(f"❌ Model not found at {model_path}")
        print("   Have you trained this style yet?")
        return
    
    # Create environment
    weights = DRIVING_STYLES[style_name]
    render_mode = 'human' if render else 'rgb_array'
    env = AdaptiveDrivingEnv(weights, render_mode=render_mode)
    
    # Run evaluation episodes
    print(f"\nRunning {n_episodes} evaluation episodes...")
    
    episode_rewards = []
    episode_lengths = []
    collision_counts = []
    
    for episode in range(n_episodes):
        obs, info = env.reset()
        episode_reward = 0
        steps = 0
        done = False
        
        while not done:
            # Get action from trained model
            action, _ = model.predict(obs, deterministic=True)
            
            # Step environment
            obs, reward, terminated, truncated, info = env.step(action)
            
            episode_reward += reward
            steps += 1
            done = terminated or truncated
        
        episode_rewards.append(episode_reward)
        episode_lengths.append(steps)
        collision_counts.append(env.collision_count)
        
        print(f"  Episode {episode+1:2d}: "
              f"Reward={episode_reward:7.2f}, "
              f"Length={steps:3d}, "
              f"Collisions={env.collision_count}")
    
    env.close()
    
    # Print statistics
    print("\n" + "=" * 70)
    print("📈 EVALUATION RESULTS")
    print("=" * 70)
    print(f"Style: {style_name}")
    print(f"Episodes: {n_episodes}")
    print(f"\nReward Statistics:")
    print(f"  Mean:   {np.mean(episode_rewards):7.2f}")
    print(f"  Std:    {np.std(episode_rewards):7.2f}")
    print(f"  Min:    {np.min(episode_rewards):7.2f}")
    print(f"  Max:    {np.max(episode_rewards):7.2f}")
    print(f"\nEpisode Length:")
    print(f"  Mean:   {np.mean(episode_lengths):7.1f} steps")
    print(f"  Std:    {np.std(episode_lengths):7.1f} steps")
    print(f"\nSafety Metrics:")
    print(f"  Total collisions: {np.sum(collision_counts)}")
    print(f"  Collision rate:   {np.mean(collision_counts):.2f} per episode")
    print("=" * 70)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Evaluate trained model')
    parser.add_argument(
        '--style',
        type=str,
        required=True,
        choices=['aggressive', 'careful', 'smooth', 'efficient'],
        help='Driving style to evaluate'
    )
    parser.add_argument(
        '--episodes',
        type=int,
        default=20,
        help='Number of episodes (default: 20)'
    )
    parser.add_argument(
        '--render',
        action='store_true',
        help='Render environment (slower)'
    )
    
    args = parser.parse_args()
    
    evaluate_model(args.style, args.episodes, args.render)