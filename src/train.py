"""
Training script for PPO agent on highway environment
"""
import os
import time
import argparse
import torch
from stable_baselines3 import PPO
from stable_baselines3.common.vec_env import DummyVecEnv
from stable_baselines3.common.callbacks import CheckpointCallback, EvalCallback

from environment import AdaptiveDrivingEnv, DRIVING_STYLES


def train_driving_style(
    style_name,
    total_timesteps=2_000_000,
    save_freq=100_000,
    eval_freq=20_000
):
    """
    Train a PPO agent for a specific driving style.
    
    Args:
        style_name: One of 'aggressive', 'careful', 'smooth', 'efficient'
        total_timesteps: How many timesteps to train
        save_freq: How often to save checkpoints
        eval_freq: How often to evaluate
    """
    # Validate style name
    if style_name not in DRIVING_STYLES:
        raise ValueError(
            f"Unknown style: {style_name}. "
            f"Must be one of {list(DRIVING_STYLES.keys())}"
        )
    
    weights = DRIVING_STYLES[style_name]
    
    # Print training configuration
    print("=" * 70)
    print(f"🚗 TRAINING PPO AGENT: {style_name.upper()} DRIVING STYLE")
    print("=" * 70)
    print(f"\nReward Weights:")
    for key, value in weights.items():
        print(f"  {key:12s}: {value:.2f}")
    print(f"\nTraining Configuration:")
    print(f"  Total timesteps: {total_timesteps:,}")
    print(f"  Checkpoint freq: {save_freq:,}")
    print(f"  Eval freq: {eval_freq:,}")
    
    # Check device
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"  Device: {device}")
    if device == 'cuda':
        print(f"  GPU: {torch.cuda.get_device_name(0)}")
    
    # Estimate training time
    estimated_hours = total_timesteps / 200_000  # Rough estimate
    print(f"  Estimated time: {estimated_hours:.1f} hours")
    print("=" * 70 + "\n")
    
    # Create directories
    os.makedirs(f'models/{style_name}/checkpoints', exist_ok=True)
    os.makedirs(f'models/{style_name}/best', exist_ok=True)
    os.makedirs(f'logs/{style_name}', exist_ok=True)
    
    # Create training and evaluation environments
    print("🏗️  Creating environments...")
    train_env = DummyVecEnv([lambda: AdaptiveDrivingEnv(weights)])
    eval_env = DummyVecEnv([lambda: AdaptiveDrivingEnv(weights)])
    print()
    
    # Setup callbacks
    checkpoint_callback = CheckpointCallback(
        save_freq=save_freq,
        save_path=f'./models/{style_name}/checkpoints/',
        name_prefix=f'ppo_{style_name}',
        save_replay_buffer=False,
        save_vecnormalize=True,
    )
    
    eval_callback = EvalCallback(
        eval_env,
        best_model_save_path=f'./models/{style_name}/best/',
        log_path=f'./logs/{style_name}/',
        eval_freq=eval_freq,
        deterministic=True,
        render=False,
        n_eval_episodes=10,
        verbose=1
    )
    
    # Create PPO model
    print("🧠 Creating PPO model...")
    model = PPO(
        policy='MlpPolicy',
        env=train_env,
        
        # Learning parameters
        learning_rate=3e-4,
        n_steps=2048,         # Steps per environment before update
        batch_size=64,        # Batch size for training
        n_epochs=10,          # Epochs per update
        
        # PPO-specific
        gamma=0.99,           # Discount factor
        gae_lambda=0.95,      # GAE parameter
        clip_range=0.2,       # PPO clipping
        
        # Regularization
        ent_coef=0.01,        # Entropy coefficient
        vf_coef=0.5,          # Value function coefficient
        max_grad_norm=0.5,    # Gradient clipping
        
        # Network architecture
        policy_kwargs=dict(
            net_arch=dict(
                pi=[256, 256],   # Policy network: 2 hidden layers
                vf=[256, 256]    # Value network: 2 hidden layers
            )
        ),
        
        # Other settings
        device=device,
        verbose=1,
        tensorboard_log=f'./logs/{style_name}/tensorboard/',
        seed=42
    )
    
    print(f"✅ Model created")
    print(f"   Policy network: [256, 256]")
    print(f"   Value network: [256, 256]")
    print()
    
    # Train
    print("=" * 70)
    print("🏋️  STARTING TRAINING")
    print("=" * 70)
    print("\n💡 Tips:")
    print("  • Press Ctrl+C to stop training (model will be saved)")
    print("  • Monitor with: tensorboard --logdir=./logs/")
    print("  • Checkpoints saved automatically")
    print("\n" + "=" * 70 + "\n")
    
    start_time = time.time()
    
    try:
        model.learn(
            total_timesteps=total_timesteps,
            callback=[checkpoint_callback, eval_callback],
            progress_bar=True,
            tb_log_name=f'ppo_{style_name}'
        )
        
        print("\n" + "=" * 70)
        print("✅ TRAINING COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        
    except KeyboardInterrupt:
        print("\n" + "=" * 70)
        print("⚠️  Training interrupted by user")
        print("=" * 70)
    
    # Calculate training time
    training_time = (time.time() - start_time) / 3600
    
    # Save final model
    final_path = f'models/{style_name}/ppo_{style_name}_final'
    model.save(final_path)
    
    # Print summary
    print(f"\n📊 TRAINING SUMMARY")
    print("=" * 70)
    print(f"Style: {style_name}")
    print(f"Timesteps trained: {model.num_timesteps:,}")
    print(f"Training time: {training_time:.2f} hours")
    print(f"\nSaved locations:")
    print(f"  Final model: {final_path}.zip")
    print(f"  Best model: models/{style_name}/best/best_model.zip")
    print(f"  Checkpoints: models/{style_name}/checkpoints/")
    print(f"  Logs: logs/{style_name}/")
    print("=" * 70)
    
    # Cleanup
    train_env.close()
    eval_env.close()
    
    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='Train PPO agent for adaptive driving'
    )
    parser.add_argument(
        '--style',
        type=str,
        required=True,
        choices=['aggressive', 'careful', 'smooth', 'efficient'],
        help='Driving style to train'
    )
    parser.add_argument(
        '--timesteps',
        type=int,
        default=2_000_000,
        help='Total training timesteps (default: 2M)'
    )
    parser.add_argument(
        '--save-freq',
        type=int,
        default=100_000,
        help='Checkpoint save frequency (default: 100k)'
    )
    parser.add_argument(
        '--eval-freq',
        type=int,
        default=20_000,
        help='Evaluation frequency (default: 20k)'
    )
    
    args = parser.parse_args()
    
    # Train the model
    model = train_driving_style(
        style_name=args.style,
        total_timesteps=args.timesteps,
        save_freq=args.save_freq,
        eval_freq=args.eval_freq
    )
    
    print("\n✅ All done!")