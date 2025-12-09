# ImitationReplay

**Play. Record. Imitate.**

ImitationReplay is a simple, cross‑platform tool that lets humans play reinforcement‑learning environments (OpenAI Gym / Gymnasium), record their demonstrations, and export standardized trajectory datasets ready for imitation learning (behavior cloning, GAIL, etc.).

## Features

- **Universal Recorder:** Works with any Gymnasium environment.
- **Simple Controls:** Map keyboard inputs to environment actions easily.
- **Standard Exports:** Save datasets as `.npz` files compatible with standard ML pipelines.
- **Developer Ready:** Python API for programmatic recording and data loading.

## Quick Start

### Installation

```bash
pip install -e .
```

### Record a Session

Run the CLI to start recording a CartPole session:

```bash
imreplay record --env CartPole-v1
```

- Use **Arrow Keys** to move.
- Press **R** to toggle recording.
- Press **ESC** to exit and save.

### Load Data for Training

```python
from imitationreplay import load_dataset

# Load the recorded dataset
obs, acts, rews, dones = load_dataset('demos/CartPole-v1_2025-12-09')

print(f"Loaded {len(obs)} steps of data.")
# Now use in your PyTorch/TensorFlow training loop
```

## Project Structure

- `src/imitationreplay`: Core package source code.
- `notebooks/`: Example notebooks for training agents using recorded data.
- `tests/`: Unit and integration tests.
- `example.py`: Quick start script to record CartPole demos.
- `showcase.py`: Script to train a BC agent on your demos and watch it play.

## Roadmap

- [ ] **MVP:** Basic CLI recorder for CartPole, .npz export.
- [ ] **v0.2:** Frame recording, custom keymaps, sampling rate control.
- [ ] **v0.3:** GUI overlay, gamepad support, cloud export.

## License

MIT
