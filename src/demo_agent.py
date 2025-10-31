"""
Demo Agent - Random policy with mode-aware behavior
Used when trained models are not available yet
"""
import numpy as np
from environment import DRIVING_STYLES


class DemoAgent:
    """
    Demo agent that simulates different driving styles using biased random actions
    This allows the UI to work even without trained models
    """
    
    def __init__(self, action_space):
        """
        Initialize demo agent
        
        Args:
            action_space: Gymnasium action space
        """
        self.action_space = action_space
        self.current_mode = 'careful'
        
        # Action biases for different modes (3 trained models)
        # highway-env typically uses discrete actions: 0=LANE_LEFT, 1=IDLE, 2=LANE_RIGHT, 3=FASTER, 4=SLOWER
        self.mode_biases = {
            'aggressive': {
                # Aggressive: prefer FASTER action
                'weights': [0.1, 0.2, 0.1, 0.5, 0.1]  # Heavy bias toward action 3 (FASTER)
            },
            'careful': {
                # Careful: prefer IDLE and SLOWER, avoid risky lane changes
                'weights': [0.05, 0.5, 0.05, 0.1, 0.3]  # Bias toward IDLE and SLOWER
            },
            'efficient': {
                # Efficient: balanced with slight preference for maintaining speed
                'weights': [0.15, 0.4, 0.15, 0.2, 0.1]  # Balanced distribution
            }
        }
    
    def set_mode(self, mode):
        """Change driving mode"""
        if mode in self.mode_biases:
            self.current_mode = mode
            print(f"🎮 Demo Agent: Switched to {mode} mode")
        else:
            print(f"⚠️  Unknown mode: {mode}")
    
    def predict(self, observation, deterministic=True):
        """
        Predict action based on current mode (mimics stable-baselines3 API)
        
        Args:
            observation: Current observation
            deterministic: Whether to use deterministic policy (ignored for demo)
        
        Returns:
            (action, None): Action and dummy state (to match SB3 API)
        """
        # Get weights for current mode
        weights = self.mode_biases[self.current_mode]['weights']
        
        # Normalize weights
        weights = np.array(weights)
        weights = weights / weights.sum()
        
        # Sample action based on weights
        if hasattr(self.action_space, 'n'):
            # Discrete action space
            n_actions = min(self.action_space.n, len(weights))
            action = np.random.choice(n_actions, p=weights[:n_actions])
        else:
            # Continuous action space (fallback to random)
            action = self.action_space.sample()
        
        return action, None
    
    def get_mode_description(self):
        """Get description of current mode behavior"""
        descriptions = {
            'aggressive': "Frequently accelerating, taking risks 🏎️",
            'careful': "Maintaining safe distance, avoiding sudden moves 🛡️",
            'efficient': "Balanced driving, optimizing fuel ⚡"
        }
        return descriptions.get(self.current_mode, "Standard driving")


class ModelManager:
    """
    Manages loading trained models or falling back to demo agent
    """
    
    def __init__(self):
        """Initialize model manager"""
        self.models = {}
        self.use_demo = {}
    
    def load_model(self, mode, model_path=None):
        """
        Load a trained model for a specific mode, or use demo agent
        
        Args:
            mode: Driving mode (aggressive, careful, efficient)
            model_path: Optional path to trained model
        
        Returns:
            model: Either trained PPO model or DemoAgent
        """
        import os
        
        # Try to load trained model from parent directory
        if model_path is None:
            # Paths to the trained models in parent directory
            mode_name_map = {
                'aggressive': 'Aggressive',
                'careful': 'careful',
                'efficient': 'efficient'
            }
            parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            parent_parent_dir = os.path.dirname(parent_dir)
            
            folder_name = mode_name_map.get(mode, mode)
            possible_paths = [
                f'{parent_parent_dir}/{folder_name}/{mode}.zip',  # ../Aggressive/aggressive.zip
                f'../{folder_name}/{mode}.zip',  # Relative path
                f'models/{mode}/best/best_model.zip',  # Old structure
                f'models/{mode}/ppo_{mode}_final.zip',
            ]
        else:
            possible_paths = [model_path]
        
        # Try each path
        for path in possible_paths:
            if os.path.exists(path):
                try:
                    from stable_baselines3 import PPO
                    print(f"✅ Loading trained {mode} model from {path}")
                    model = PPO.load(path)
                    self.models[mode] = model
                    self.use_demo[mode] = False
                    return model
                except Exception as e:
                    print(f"⚠️  Failed to load {mode} model: {e}")
        
        # Fallback to demo agent
        print(f"🎮 Using demo agent for {mode} mode (no trained model found)")
        from environment import AdaptiveDrivingEnv
        temp_env = AdaptiveDrivingEnv(DRIVING_STYLES[mode])
        demo_agent = DemoAgent(temp_env.action_space)
        demo_agent.set_mode(mode)
        temp_env.close()
        
        self.models[mode] = demo_agent
        self.use_demo[mode] = True
        return demo_agent
    
    def get_model(self, mode):
        """Get model for specific mode (load if not already loaded)"""
        if mode not in self.models:
            return self.load_model(mode)
        return self.models[mode]
    
    def is_demo(self, mode):
        """Check if using demo agent for this mode"""
        return self.use_demo.get(mode, True)
    
    def get_all_modes_status(self):
        """Get status of all modes (trained vs demo)"""
        status = {}
        for mode in ['aggressive', 'careful', 'efficient']:
            if mode in self.models:
                status[mode] = 'demo' if self.use_demo[mode] else 'trained'
            else:
                status[mode] = 'not_loaded'
        return status


# Test the demo agent
if __name__ == "__main__":
    print("🎮 Testing Demo Agent\n")
    
    from environment import AdaptiveDrivingEnv
    
    # Create environment
    env = AdaptiveDrivingEnv(DRIVING_STYLES['aggressive'])
    
    # Create demo agent
    agent = DemoAgent(env.action_space)
    
    print(f"Action space: {env.action_space}")
    print(f"Number of actions: {env.action_space.n}\n")
    
    # Test different modes (3 trained models)
    modes = ['aggressive', 'careful', 'efficient']
    
    for mode in modes:
        agent.set_mode(mode)
        print(f"\n{mode.upper()} mode - {agent.get_mode_description()}")
        print("Sample actions: ", end="")
        
        # Generate 20 sample actions to see distribution
        actions = [agent.predict(None)[0] for _ in range(20)]
        print(actions)
        
        # Show action distribution
        unique, counts = np.unique(actions, return_counts=True)
        print("Distribution: ", dict(zip(unique, counts)))
    
    env.close()
    
    print("\n\n🧪 Testing Model Manager\n")
    manager = ModelManager()
    
    # Load all modes
    for mode in modes:
        model = manager.get_model(mode)
        is_demo = manager.is_demo(mode)
        print(f"{mode}: {'Demo Agent' if is_demo else 'Trained Model'}")
    
    print(f"\n📊 All modes status: {manager.get_all_modes_status()}")

