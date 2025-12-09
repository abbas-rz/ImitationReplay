import sys
import os

# Add src to path so we can import imitationreplay without installing it
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from imitationreplay import Recorder

def main():
    print("Starting ImitationReplay CartPole Demo...")
    
    # Check for dependencies
    try:
        import gymnasium
        import pygame
        import numpy
    except ImportError as e:
        print(f"Error: Missing dependency {e.name}. Please run: pip install -r requirements.txt")
        return

    # Create recorder
    recorder = Recorder(env_id="CartPole-v1", output_dir="demos", fps=24)
    
    # Start session
    recorder.start_session()

if __name__ == "__main__":
    main()
