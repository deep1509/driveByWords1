"""
Custom highway environment with adaptive reward weights
"""
import gymnasium as gym
import highway_env
import numpy as np


class AdaptiveDrivingEnv(gym.Wrapper):
    """
    Highway environment wrapper with customizable reward weights.
    Each training run uses FIXED weights for one driving style.
    """
    
    def __init__(self, reward_weights, render_mode=None):
        """
        Initialize environment with specific reward weights.
        
        Args:
            reward_weights: Dict with keys: speed, safety, smoothness, efficiency
            render_mode: 'human', 'rgb_array', or None
        """
        # Create base highway environment
        env = gym.make('highway-v0', render_mode=render_mode)
        super().__init__(env)
        
        # Store reward weights for this training session
        self.reward_weights = reward_weights
        self.previous_action = None
        self.collision_count = 0
        
        print(f"✅ Environment initialized with weights:")
        for key, value in reward_weights.items():
            print(f"   {key:12s}: {value:.2f}")
    
    def reset(self, **kwargs):
        """Reset environment and tracking variables"""
        self.previous_action = None
        self.collision_count = 0
        return super().reset(**kwargs)
    
    def step(self, action):
        """
        Execute action and return custom reward based on weights
        """
        # Execute action in base environment
        obs, base_reward, terminated, truncated, info = super().step(action)
        
        # Calculate custom weighted reward
        custom_reward = self._calculate_weighted_reward(obs, action, info)
        
        # Update tracking
        self.previous_action = action
        
        return obs, custom_reward, terminated, truncated, info
    
    def _calculate_weighted_reward(self, obs, action, info):
        """
        Calculate reward based on current reward weights.
        
        Components:
        1. Speed: Encourage maintaining target highway speed
        2. Safety: Penalize collisions and close calls
        3. Smoothness: Penalize jerky steering/acceleration
        4. Efficiency: Reward lane keeping and fuel efficiency
        """
        ego_vehicle = self.env.unwrapped.vehicle
        
        # 1. SPEED REWARD
        current_speed = ego_vehicle.speed  # m/s
        target_speed = 30.0  # Highway target speed
        speed_diff = abs(current_speed - target_speed)
        speed_reward = -speed_diff / target_speed
        # Range: [-1, 0], where 0 is perfect speed
        
        # 2. SAFETY REWARD
        if ego_vehicle.crashed:
            safety_reward = -10.0  # Large penalty for collision
            self.collision_count += 1
        else:
            # Calculate minimum distance to other vehicles
            min_distance = float('inf')
            for vehicle in self.env.unwrapped.road.vehicles:
                if vehicle != ego_vehicle:
                    distance = np.linalg.norm(
                        ego_vehicle.position - vehicle.position
                    )
                    min_distance = min(min_distance, distance)
            
            # Penalize if too close
            safe_distance = 15.0  # meters
            if min_distance < safe_distance:
                safety_reward = -5.0 * (1 - min_distance / safe_distance)
            else:
                safety_reward = 0.0
        
        # 3. SMOOTHNESS REWARD
        if self.previous_action is not None:
            # Penalize large changes in action
            action_change = abs(action - self.previous_action)
            smoothness_reward = -float(action_change) * 2.0
        else:
            smoothness_reward = 0.0
        
        # 4. EFFICIENCY REWARD
        # Simple lane keeping bonus
        efficiency_reward = 0.1
        
        # COMBINE WITH WEIGHTS
        total_reward = (
            self.reward_weights['speed'] * speed_reward +
            self.reward_weights['safety'] * safety_reward +
            self.reward_weights['smoothness'] * smoothness_reward +
            self.reward_weights['efficiency'] * efficiency_reward
        )
        
        return total_reward


# Define all driving styles (3 trained models)
DRIVING_STYLES = {
    'aggressive': {
        'speed': 0.7,
        'safety': 0.1,
        'smoothness': 0.1,
        'efficiency': 0.1
    },
    'careful': {
        'speed': 0.1,
        'safety': 0.6,
        'smoothness': 0.2,
        'efficiency': 0.1
    },
    'efficient': {
        'speed': 0.2,
        'safety': 0.2,
        'smoothness': 0.2,
        'efficiency': 0.4
    }
}


if __name__ == "__main__":
    # Test the environment
    print("\n🧪 Testing AdaptiveDrivingEnv...\n")
    
    # Test with careful driving style
    test_env = AdaptiveDrivingEnv(
        reward_weights=DRIVING_STYLES['careful'],
        render_mode='human'
    )
    
    obs, info = test_env.reset()
    print(f"\nObservation shape: {obs.shape}")
    print(f"Action space: {test_env.action_space}")
    
    # Run a few steps
    print("\nRunning 100 random steps...")
    for step in range(100):
        action = test_env.action_space.sample()
        obs, reward, terminated, truncated, info = test_env.step(action)
        
        if terminated or truncated:
            obs, info = test_env.reset()
    
    print(f"\n✅ Environment test complete!")
    print(f"   Collisions during test: {test_env.collision_count}")
    test_env.close()