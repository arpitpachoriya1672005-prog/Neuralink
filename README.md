# Kinesis Trajectory Analytics

A sophisticated analytical toolkit designed to ingest, process, and decode raw two-dimensional kinematic data (specifically planar velocity over time) to reconstruct original movement signatures.

## Overview

Kinesis is heavily geared towards mapping kinematic vectors back to physical trajectories. By negating irrelevant vertical axes and focusing purely on signal-rich horizontal components, it filters noise and isolates meaningful "flick" gestures for programmatic and manual review.

## Architecture

The project has been architected using clean domain-driven principles for scalability and maintainability.

```text
/
├── trajectory_decoder.py    # Primary application entrypoint
├── mouse_velocities.csv     # Input telemetry data
├── app/
│   ├── __init__.py          
│   ├── setup.py             # Dependency bootstrapping and environment config
│   ├── infrastructure.py    # Persistence and data ingestion layer
│   ├── domain.py            # Core kinematic transformations and heuristics
│   └── ui.py                # Command-line reporting and graphic visualizers
└── README.md                # Documentation footprint
```

## Core Mechanics

### 1. Vector Integration
Position is mathematically derived from velocity streams using discrete cumulative integration:
`P_{x}(t) = \sum V_{x}(\tau) \Delta \tau`
We operate under a normalized time interval logic and eliminate `V_y` completely to focus on the primary signal band.

### 2. State Mapping & Heuristics
A sophisticated state machine iterates through the dataset to distinguish signal from noise. Using absolute magnitude gating and minimum-sample-length prerequisites, distinct 'movement events' are isolated from resting states.

### 3. Symbolic Data Reduction
Large datasets are challenging to grok at scale. Kinesis compresses movement patterns into abstract unicode strings (`_`, `△`, `▲`) to map velocity tiers into human-readable waveforms. 

## Quick Start

1. Guarantee `mouse_velocities.csv` resides at the project root.
2. Launch the analysis pipeline:
   ```bash
   python trajectory_decoder.py
   ```
   *Note: Core scientific packages (`pandas`, `matplotlib`) are automatically bootstrapped if absent.*
3. Review the terminal metrics and graphical plots.
4. Derive the hidden pattern and submit your inference when prompted.
