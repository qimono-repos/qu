# ELSTARU Posture & Layout Specification

## Overview
ELSTARU is a foldable-first application. It adapts its UI based on the physical state of the device to provide the most appropriate visualization of quantum search results.

## Layout Modes

### 1. COMPACT
- **Trigger**: Window width is `COMPACT` (typically < 600dp).
- **UX**: Standard portrait phone experience.
- **Visualization**: Vertical bar charts (BILDIGO).

### 2. FULLY OPEN
- **Trigger**: Window width is `EXPANDED` or `MEDIUM` AND not in Tabletop posture.
- **UX**: Large flat surface experience (tablet/unfolded).
- **Visualization**: Top-down probability heatmap.

### 3. TABLETOP
- **Trigger**: Device is in a `HALF_OPENED` state with a horizontal fold.
- **UX**: The hinge acts as a semantic divider.
    - **Upper Half**: Observation (3D extruded probability visualization).
    - **Lower Half**: Analysis & Control (Grover Report instrument).

## Detection Logic
The application uses `androidx.compose.material3.adaptive` to monitor `WindowAdaptiveInfo`.
Mapping is performed by `PostureDetector` which outputs an `ElstaruLayoutMode`.

## State Continuity
All quantum experiment states (marked state, probabilities, iterations) must be preserved during layout transitions. A fold/unfold event is a layout change, not a state reset.
