import sys
import os
import glob
import numpy as np
import time
import gymnasium as gym

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from imitationreplay import load_dataset

def main():
    # Check for torch
    try:
        import torch
        import torch.nn as nn
        import torch.optim as optim
    except ImportError:
        print("Error: PyTorch is required for training. Please run: pip install torch")
        return

    print("=== Imitation Learning Showcase ===")
    
    # 1. Load Data
    demos_dir = "demos"
    print(f"Loading demos from {demos_dir}...")
    files = glob.glob(os.path.join(demos_dir, "*.npz"))
    
    if not files:
        print("No demo files found! Please record some episodes first using example.py")
        return

    all_obs = []
    all_acts = []

    for f in files:
        try:
            obs, acts, _, _ = load_dataset(f)
            all_obs.append(obs)
            all_acts.append(acts)
        except Exception as e:
            print(f"Skipping {f}: {e}")

    if not all_obs:
        print("No valid data loaded.")
        return

    # Concatenate all episodes
    X = np.concatenate(all_obs)
    y = np.concatenate(all_acts)

    print(f"Training on {len(X)} samples...")

    # 2. Define Model
    class PolicyNetwork(nn.Module):
        def __init__(self, obs_dim, act_dim):
            super().__init__()
            self.net = nn.Sequential(
                nn.Linear(obs_dim, 64),
                nn.ReLU(),
                nn.Linear(64, 64),
                nn.ReLU(),
                nn.Linear(64, act_dim)
            )

        def forward(self, x):
            return self.net(x)

    # Convert to tensors
    X_tensor = torch.FloatTensor(X)
    y_tensor = torch.LongTensor(y)

    # Setup model
    obs_dim = X.shape[1]
    # CartPole has 2 actions (0, 1)
    act_dim = 2 
    
    model = PolicyNetwork(obs_dim, act_dim)
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    criterion = nn.CrossEntropyLoss()

    # 3. Train
    epochs = 50
    print(f"Training for {epochs} epochs...")
    for epoch in range(epochs):
        optimizer.zero_grad()
        logits = model(X_tensor)
        loss = criterion(logits, y_tensor)
        loss.backward()
        optimizer.step()
        
        if (epoch+1) % 10 == 0:
            print(f"Epoch {epoch+1}/{epochs}, Loss: {loss.item():.4f}")

    print("Training complete.")

    # 4. Showcase
    print("\nStarting Showcase... (Press Ctrl+C to stop)")
    env = gym.make("CartPole-v1", render_mode="human")
    
    try:
        while True:
            obs, _ = env.reset()
            done = False
            total_reward = 0
            
            while not done:
                # Prepare observation
                obs_tensor = torch.FloatTensor(obs).unsqueeze(0)
                
                # Get action from model
                with torch.no_grad():
                    logits = model(obs_tensor)
                    action = torch.argmax(logits, dim=1).item()
                
                obs, reward, terminated, truncated, _ = env.step(action)
                total_reward += reward
                done = terminated or truncated
                
                # Limit FPS for viewing pleasure
                # time.sleep(0.02) 
            
            print(f"AI Episode finished with reward: {total_reward}")
            time.sleep(1) # Pause briefly between episodes
            
    except KeyboardInterrupt:
        print("\nShowcase stopped.")
    finally:
        env.close()

if __name__ == "__main__":
    main()
