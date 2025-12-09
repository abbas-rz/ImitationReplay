# ImitationReplay Development Plan

## Phase 1: MVP Core (Sprint 0)
**Goal:** A working CLI tool to record CartPole episodes to `.npz` files using keyboard input.

### 1. Project Setup
- [ ] Initialize project structure (setup.py/pyproject.toml, src/imitationreplay, tests).
- [ ] Set up dependencies: `gymnasium`, `numpy`, `pygame` (for cross-platform input/windowing), `click` (for CLI).

### 2. Core Recorder Implementation (`src/imitationreplay/recorder.py`)
- [ ] Create `Recorder` class.
- [ ] Implement `start_session()` to launch Gym environment.
- [ ] Implement input handling (PyGame event loop).
- [ ] Implement `step()` loop with data capture (obs, action, reward, done, info).
- [ ] Implement `stop_session()` and cleanup.

### 3. Data Management (`src/imitationreplay/io.py`)
- [ ] Define internal data buffer structure.
- [ ] Implement `save_dataset(path, format='npz')`.
- [ ] Implement `load_dataset(path)` helper.
- [ ] Create `manifest.json` generation logic.

### 4. CLI Interface (`src/imitationreplay/cli.py`)
- [ ] Implement `imreplay record --env <id>` command.
- [ ] Implement basic keymap configuration (hardcoded presets first, e.g., Arrow Keys for CartPole).

### 5. Verification
- [ ] Create `notebooks/demo_record_and_train.ipynb`.
- [ ] Verify recorded data can be loaded and shapes are correct.

## Phase 2: Enhanced Features (Sprint 1)
**Goal:** Support more environments, frame recording, and better UX.

### 1. Advanced Recording
- [ ] Add frame recording support (render mode 'rgb_array').
- [ ] Implement frame compression/storage strategy.
- [ ] Add sampling frequency control (`sample_every=N`).

### 2. Keymapping System
- [ ] Create `Keymap` class/interface.
- [ ] Implement JSON-based keymap configuration.
- [ ] Add CLI command to list/select presets.

### 3. Robustness
- [ ] Add logging and error handling.
- [ ] Add "Safety Checks" (warn on long no-ops).

## Phase 3: UI & Polish (Sprint 2)
**Goal:** GUI for configuration and easier usage.

- [ ] Improve the PyGame window overlay (show recording status, FPS).
- [ ] Implement a simple GUI for keymapping (if needed, or stick to config files).
- [ ] Add `imreplay export` command for format conversion.

## Directory Structure
```
ImitationReplay/
├── README.md
├── PLAN.md
├── pyproject.toml       # Dependencies and package config
├── src/
│   └── imitationreplay/
│       ├── __init__.py
│       ├── cli.py       # Entry point
│       ├── recorder.py  # Main logic
│       ├── io.py        # Save/Load logic
│       ├── keymaps.py   # Input handling
│       └── utils.py
├── tests/
│   ├── test_recorder.py
│   └── test_io.py
└── notebooks/
    └── demo_bc.ipynb    # Behavior Cloning example
```
