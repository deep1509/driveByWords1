import pygame
import gymnasium as gym
import numpy as np
from stable_baselines3 import PPO
from environment import AdaptiveDrivingEnv, DRIVING_STYLES
import sys
import os

class DrivingStyleUI:
    def __init__(self):
        # Initialize Pygame
        pygame.init()
        
        # Screen dimensions
        self.WIDTH = 1200
        self.HEIGHT = 800
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Drive by Words - Adaptive Driving")
        
        # Colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.GRAY = (200, 200, 200)
        self.BLUE = (100, 150, 255)
        self.GREEN = (100, 255, 100)
        self.RED = (255, 100, 100)
        self.YELLOW = (255, 255, 100)
        
        # Fonts
        self.title_font = pygame.font.Font(None, 48)
        self.button_font = pygame.font.Font(None, 32)
        self.info_font = pygame.font.Font(None, 24)
        
        # Driving styles (now with capitalized keys for display)
        self.styles = {
            'Aggressive': 'aggressive',
            'Careful': 'careful',
            'Smooth': 'smooth',
            'Efficient': 'efficient',
        }
        
        # Load models for each style
        self.models = {}
        for display_name, style_key in self.styles.items():
            model_path = f'models/{style_key}/best/best_model'
            if os.path.exists(f"{model_path}.zip"):
                print(f"Loading {display_name} model from {model_path}...")
                self.models[display_name] = PPO.load(model_path)
            else:
                # Try final model
                final_path = f'models/{style_key}/ppo_{style_key}_final'
                if os.path.exists(f"{final_path}.zip"):
                    print(f"Loading {display_name} model from {final_path}...")
                    self.models[display_name] = PPO.load(final_path)
                else:
                    print(f"⚠️  No trained model found for {display_name} style")
                    print(f"    Creating untrained model. Train with: python src/train.py --style {style_key}")
                    # Create a dummy model
                    temp_env = AdaptiveDrivingEnv(DRIVING_STYLES[style_key])
                    self.models[display_name] = PPO('MlpPolicy', temp_env, verbose=0)
                    temp_env.close()
        
        # Start with Careful style
        self.current_style = 'Careful'
        style_key = self.styles[self.current_style]
        self.env = AdaptiveDrivingEnv(DRIVING_STYLES[style_key], render_mode='rgb_array')
        self.obs, _ = self.env.reset()
        
        # Buttons
        self.buttons = self._create_buttons()
        
        # Stats
        self.episode_reward = 0
        self.step_count = 0
        self.collision_count = 0
        
        # Clock
        self.clock = pygame.time.Clock()
        self.running = True
        
    def _create_buttons(self):
        """Create style selection buttons"""
        buttons = []
        button_width = 250
        button_height = 60
        start_y = 100
        spacing = 80
        
        colors = [self.RED, self.GREEN, self.BLUE, self.YELLOW]
        
        for i, (style_name, color) in enumerate(zip(self.styles.keys(), colors)):
            button = {
                'rect': pygame.Rect(50, start_y + i * spacing, button_width, button_height),
                'style': style_name,
                'color': color,
                'text': style_name
            }
            buttons.append(button)
        
        return buttons
    
    def draw_button(self, button, is_active=False):
        """Draw a style button"""
        color = button['color'] if not is_active else tuple(min(c + 50, 255) for c in button['color'])
        
        # Draw button rectangle
        pygame.draw.rect(self.screen, color, button['rect'], border_radius=10)
        pygame.draw.rect(self.screen, self.BLACK, button['rect'], 3, border_radius=10)
        
        # Draw text
        text = self.button_font.render(button['text'], True, self.BLACK)
        text_rect = text.get_rect(center=button['rect'].center)
        self.screen.blit(text, text_rect)
        
        # Active indicator
        if is_active:
            indicator = self.info_font.render("ACTIVE", True, self.BLACK)
            self.screen.blit(indicator, (button['rect'].x + 10, button['rect'].y + button['rect'].height + 5))
    
    def draw_info_panel(self):
        """Draw information panel"""
        panel_x = 350
        panel_y = 100
        panel_width = 800
        panel_height = 600
        
        # Background
        pygame.draw.rect(self.screen, self.GRAY, (panel_x, panel_y, panel_width, panel_height), border_radius=10)
        pygame.draw.rect(self.screen, self.BLACK, (panel_x, panel_y, panel_width, panel_height), 3, border_radius=10)
        
        # Environment rendering
        try:
            # Get RGB array from environment
            rgb_array = self.env.render()
            if rgb_array is not None:
                # Convert to pygame surface
                surf = pygame.surfarray.make_surface(np.transpose(rgb_array, (1, 0, 2)))
                surf = pygame.transform.scale(surf, (panel_width - 20, 400))
                self.screen.blit(surf, (panel_x + 10, panel_y + 10))
        except:
            # Fallback: just show text
            text = self.title_font.render("Driving Simulation", True, self.BLACK)
            self.screen.blit(text, (panel_x + 200, panel_y + 150))
        
        # Stats
        stats_y = panel_y + 430
        stats = [
            f"Current Style: {self.current_style}",
            f"Episode Reward: {self.episode_reward:.2f}",
            f"Steps: {self.step_count}",
            f"Collisions: {self.collision_count}",
        ]
        
        for i, stat in enumerate(stats):
            text = self.info_font.render(stat, True, self.BLACK)
            self.screen.blit(text, (panel_x + 20, stats_y + i * 30))
        
        # Weight visualization
        weights_y = stats_y + 130
        weight_text = self.info_font.render("Reward Weights:", True, self.BLACK)
        self.screen.blit(weight_text, (panel_x + 20, weights_y))
        
        style_key = self.styles[self.current_style]
        weights = DRIVING_STYLES[style_key]
        bar_y = weights_y + 30
        bar_height = 20
        max_bar_width = 300
        
        for i, (key, value) in enumerate(weights.items()):
            # Label
            label = self.info_font.render(f"{key}:", True, self.BLACK)
            self.screen.blit(label, (panel_x + 20, bar_y + i * 30))
            
            # Bar
            bar_width = int(value * max_bar_width)
            pygame.draw.rect(self.screen, self.BLUE, (panel_x + 150, bar_y + i * 30, bar_width, bar_height))
            pygame.draw.rect(self.screen, self.BLACK, (panel_x + 150, bar_y + i * 30, max_bar_width, bar_height), 2)
            
            # Value
            value_text = self.info_font.render(f"{value:.2f}", True, self.BLACK)
            self.screen.blit(value_text, (panel_x + 460, bar_y + i * 30))
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                
                # Check button clicks
                for button in self.buttons:
                    if button['rect'].collidepoint(mouse_pos):
                        # Change driving style
                        self.current_style = button['style']
                        style_key = self.styles[self.current_style]
                        # Recreate environment with new weights
                        self.env.close()
                        self.env = AdaptiveDrivingEnv(DRIVING_STYLES[style_key], render_mode='rgb_array')
                        self.obs, _ = self.env.reset()
                        print(f"🚗 Switched to {self.current_style} style")
    
    def update_simulation(self):
        """Update driving simulation"""
        # Get action from current style's model
        model = self.models[self.current_style]
        action, _ = model.predict(self.obs, deterministic=True)
        
        # Step environment
        self.obs, reward, terminated, truncated, info = self.env.step(action)
        
        # Update stats
        self.episode_reward += reward
        self.step_count += 1
        
        if self.env.unwrapped.vehicle.crashed:
            self.collision_count += 1
        
        # Reset if episode ended
        if terminated or truncated:
            self.obs, _ = self.env.reset()
            self.episode_reward = 0
            self.step_count = 0
    
    def run(self):
        """Main loop"""
        while self.running:
            # Handle events
            self.handle_events()
            
            # Update simulation
            self.update_simulation()
            
            # Clear screen
            self.screen.fill(self.WHITE)
            
            # Draw title
            title = self.title_font.render("Drive by Words", True, self.BLACK)
            self.screen.blit(title, (self.WIDTH // 2 - title.get_width() // 2, 20))
            
            # Draw buttons
            for button in self.buttons:
                is_active = (button['style'] == self.current_style)
                self.draw_button(button, is_active)
            
            # Draw info panel
            self.draw_info_panel()
            
            # Update display
            pygame.display.flip()
            
            # Control FPS
            self.clock.tick(30)  # 30 FPS
        
        # Cleanup
        self.env.close()
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    ui = DrivingStyleUI()
    ui.run()