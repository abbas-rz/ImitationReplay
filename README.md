<img width="1700" height="460" alt="github-header-banner (1)" src="https://github.com/user-attachments/assets/6a607fb9-e859-4d76-a832-71631661c9d7" />

---

**Play. Record. Imitate.**  
A focused toolkit for capturing human demonstrations in Gym/Gymnasium environments and exporting research-ready trajectory datasets.

<p align="center">
  <img width="80%" src="https://github.com/user-attachments/assets/a15d3fb2-3202-42cb-9b46-4f3a3a1f5fb7" alt="ImitationReplay demo"/>
</p>

<p align="center">
  <a href="#"><img alt="status" src="https://img.shields.io/badge/status-alpha-orange?style=for-the-badge"></a>
  <a href="#"><img alt="python" src="https://img.shields.io/badge/python-3.9%2B-blue?style=for-the-badge"></a>
  <a href="#"><img alt="license" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge"></a>
</p>

---

## Overview

ImitationReplay provides a minimal, dependable interface for collecting human demonstrations in reinforcement-learning environments. Designed for reproducible research and rapid iteration, it produces compact, standardized trajectory files ready for use in behavior cloning, adversarial imitation, and offline RL experiments.

Principles:  
- minimal surface area  
- reproducible, timestamped exports  
- predictable structure & metadata  

---

## Highlights

- Universal recorder for Gymnasium environments (discrete and continuous)  
- Configurable keymaps and sampling rates  
- Exports compact `.npz` trajectories with observations, actions, rewards, dones, and metadata  
- Lightweight Python API for programmatic control and dataset loading  
- Cross-platform with no heavy dependencies  

---

## Installation

Install in editable mode: `pip install -e .`  
(When published: `pip install imitationreplay`. COMING SOON)

---

## Recording a Session (CLI)

Start recording:  
`imreplay record --env CartPole-v1`

Controls:  
- Arrow keys — interact with the environment  
- R — toggle recording  
- ESC — exit and save  

Saved recordings appear under `demos/` with timestamped filenames and metadata.

---

## Loading Data in Python

Example usage conceptually:  
`from imitationreplay import load_dataset`  
`obs, acts, rews, dones, meta = load_dataset("demos/CartPole-v1_YYYY-MM-DD_HHMMSS")`  
`print("steps:", len(obs))`

Use directly in behavior cloning or imitation-learning pipelines.

---

## Project Layout

src/imitationreplay/ — library code  
notebooks/ — reproducible examples and training notebooks  
tests/ — unit and integration tests  
example.py — minimal demonstration recorder  
showcase.py — example behavior-cloning trainer  

---

## File Format

Exports consist of:  
- observations (float array)  
- actions (int or float)  
- rewards (float array)  
- dones (bool array)  
- meta.json (env id, seed, timestamp, keymap, fps, etc.)

Naming convention:  
ENVNAME_YYYY-MM-DD_HHMMSS.npz + accompanying .meta.json

---

## API Surface

- `imreplay.record(...)` — programmatic demo recorder  
- `imreplay.load_dataset(path)` — loads trajectory arrays + metadata  
- CLI commands: `record`, `list`, `inspect`  

---


## Citation

If this tool supports your work, cite:  
ImitationReplay — A human demonstration recorder for Gymnasium environments. GitHub: github.com/<org>/ImitationReplay

---

## Contribution

PRs welcome. Guidelines:  
- small, focused PRs  
- maintain backward compatibility in export format  

---

## License

MIT — permissive and research-friendly.
