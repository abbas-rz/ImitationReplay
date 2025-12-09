import numpy as np
import os
import json
from datetime import datetime

def save_dataset(buffer, filepath):
    """
    Saves a list of steps (buffer) to an .npz file.
    """
    # Convert list of dicts to dict of lists/arrays
    data = {
        'obs': np.array([step['obs'] for step in buffer]),
        'actions': np.array([step['action'] for step in buffer]),
        'rewards': np.array([step['reward'] for step in buffer]),
        'dones': np.array([step['done'] for step in buffer]),
    }
    
    np.savez(filepath, **data)
    print(f"Saved {len(buffer)} steps to {filepath}")

def load_dataset(filepath):
    """
    Loads an .npz dataset.
    """
    data = np.load(filepath)
    return data['obs'], data['actions'], data['rewards'], data['dones']
