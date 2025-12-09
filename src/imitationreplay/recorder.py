import gymnasium as gym
import pygame
import numpy as np
import os
import time
from .io import save_dataset

class Recorder:
    def __init__(self, env_id, output_dir='demos', fps=30):
        self.env_id = env_id
        self.output_dir = output_dir
        self.fps = fps
        self.env = None
        self.recording = False
        self.current_episode = []
        self.episode_count = 0
        self.last_action = 0 # To prevent drift when no key is pressed

    def start_session(self):
        """
        Launches the environment and starts the recording loop.
        """
        # Initialize Gym with render_mode='rgb_array' to get frames for our PyGame window
        self.env = gym.make(self.env_id, render_mode="rgb_array")
        
        # Initialize PyGame
        pygame.init()
        pygame.font.init()
        font = pygame.font.SysFont('Arial', 24)
        pygame.display.set_caption(f"ImitationReplay - {self.env_id}")
        
        # Reset env to get initial frame and dimensions
        obs, _ = self.env.reset()
        frame = self.env.render()
        
        if frame is None:
             # Fallback dimensions if render returns nothing
             screen_width, screen_height = 640, 480
        else:
             screen_height, screen_width, _ = frame.shape
             
        screen = pygame.display.set_mode((screen_width, screen_height))
        clock = pygame.time.Clock()
        
        running = True
        paused = True # Start paused so user can get ready
        
        print(f"\n=== Session started for {self.env_id} ===")
        print("Controls:")
        print("  [Left Arrow]  : Push Left")
        print("  [Right Arrow] : Push Right")
        print("  [SPACE]       : Start/Pause Episode")
        print("  [R]           : Toggle Recording (Red dot = ON)")
        print("  [ESC]         : Quit")
        print("==========================================\n")

        while running:
            # 1. Event Handling & Input
            action = 0 
            
            # Handle PyGame events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        self.toggle_recording()
                    elif event.key == pygame.K_SPACE:
                        paused = not paused

            # Handle Continuous Key States
            keys = pygame.key.get_pressed()
            
            # Improved Keymap for CartPole
            if keys[pygame.K_LEFT]:
                action = 0
                self.last_action = 0
            elif keys[pygame.K_RIGHT]:
                action = 1
                self.last_action = 1
            else:
                # "No-Op" simulation: Alternate action to average 0 force
                # This prevents the cart from drifting left when no key is pressed
                action = 1 - self.last_action
                self.last_action = action

            # 2. Step Environment (only if not paused)
            if not paused:
                obs, reward, terminated, truncated, info = self.env.step(action)
                done = terminated or truncated
            else:
                # If paused, we don't step, but we might want to re-render or just wait
                done = False
                reward = 0

            # 3. Render to PyGame Window
            frame = self.env.render()
            if frame is not None:
                # Pygame expects (W, H, C), Gym provides (H, W, C)
                surf = pygame.surfarray.make_surface(frame.swapaxes(0, 1))
                screen.blit(surf, (0, 0))
            
            # Overlay UI
            if self.recording:
                pygame.draw.circle(screen, (255, 0, 0), (30, 30), 10)
            
            if paused:
                text = font.render("PAUSED - Press SPACE", True, (255, 255, 0))
                screen.blit(text, (screen_width//2 - 100, screen_height//2))

            pygame.display.flip()
            
            # 4. Record Data
            if self.recording and not paused:
                self.current_episode.append({
                    'obs': obs,
                    'action': action,
                    'reward': reward,
                    'done': done,
                    'info': info
                })

            # 5. Handle Episode End
            if done:
                if self.recording and len(self.current_episode) > 0:
                    self.save_episode()
                
                print(f"Episode finished. Steps: {len(self.current_episode)}")
                obs, _ = self.env.reset()
                self.current_episode = []
                paused = True # Pause after death so user can recover
            
            clock.tick(self.fps)
        
        self.env.close()
        pygame.quit()

    def toggle_recording(self):
        self.recording = not self.recording
        state = "STARTED" if self.recording else "PAUSED"
        print(f"Recording {state}")
        if not self.recording and len(self.current_episode) > 0:
             # If we stop mid-episode, maybe save what we have? 
             # Or just discard? Let's keep it in memory until done or explicit save.
             # For now, we only save on 'done'.
             pass

    def save_episode(self):
        self.episode_count += 1
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            
        timestamp = int(time.time())
        filename = f"{self.env_id}_ep{self.episode_count}_{timestamp}.npz"
        filepath = os.path.join(self.output_dir, filename)
        
        save_dataset(self.current_episode, filepath)
