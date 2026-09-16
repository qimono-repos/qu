# ELSTARU: Foldable Grover Search Feature Journal

## Overview
This feature implements a "foldable-first" architecture for the Elstaru quantum search demo. The application now dynamically detects device posture and adapts the BILDIGO visualization system to provide the most effective representation of Grover search results based on physical screen geometry.

## Dependency Updates
Managed via `gradle/libs.versions.toml`:
*   **androidx.window**: `1.5.1` (Added for hinge/fold diagnostics)
*   **androidx.lifecycle-viewmodel-compose**: `2.6.1` (Added for clean state management)
*   **androidx.compose.material3.adaptive**: (Leveraged for `WindowAdaptiveInfo`)

## Implementation Journal

### 1. Foundation & Posture Detection
*   **Enum Definition**: Created `ElstaruLayoutMode` (`COMPACT`, `FULLY_OPEN`, `TABLETOP`).
*   **Detector Logic**: Implemented `PostureDetector` to map hardware states to semantic modes. It prioritizes `isTabletop` detection followed by `WindowSizeClass` breakpoints.
*   **Telemetry**: Built a `DebugTelemetryScreen` to visualize raw hardware data during development.

### 2. Quantum Data Architecture
*   **Model**: Created `GroverModel.kt` with `GroverProbability` and `GroverExperimentState`.
*   **State Persistence**: Implemented `GroverViewModel` to hold the "Source of Truth." This ensures that folding the device changes the *view*, but never resets the *experiment*.
*   **Sample Data**: Hardcoded the `011` marked state results using standard Grover probability distributions (~0.945 for success).

### 3. Adaptive Layouts
Created `ElstaruPosturedLayouts.kt` containing:
*   **Compact**: A vertical, scrollable layout for standard phone use.
*   **Fully Open**: A two-column "tablet" view for unfolded surfaces.
*   **Tabletop**: A dual-pane layout using the physical fold as a semantic boundary (Observation vs. Analysis).

### 4. BILDIGO Visualization Suite
Custom renderers implemented in `BildigoVisualizations.kt`:
*   **Vertical Bars**: Clean legible charts for Compact mode.
*   **Probability Heatmap**: Top-down spatial representation for Fully Open mode.
*   **Extruded Heights**: A hybrid 3D effect for Tabletop mode where probability is encoded in both height and color intensity (Qimono Gold).

### 5. Scientific Instrument UI
*   **Grover Instrument Report**: A custom component designed to look like a premium scientific instrument. Features include a monospace recessed display, mathematical registers, and glass-like action surfaces.

## File Inventory

### New Files
*   `layout/ElstaruLayoutMode.kt`: Semantic mode definitions.
*   `layout/PostureDetector.kt`: Logic for adaptive mapping.
*   `model/GroverModel.kt`: Quantum data structures.
*   `viewmodel/GroverViewModel.kt`: Central state holder.
*   `ui/debug/DebugTelemetryScreen.kt`: Diagnostic tools.
*   `ui/components/CommonUi.kt`: Shared headers and text styles.
*   `ui/components/BildigoVisualizations.kt`: Custom Canvas renderers.
*   `ui/components/GroverInstrumentReport.kt`: Scientific readout panel.
*   `ui/layouts/ElstaruPosturedLayouts.kt`: Posture-specific compositions.
*   `docs/ELSTARU_POSTURE_SPEC.md`: Engineering triggers and UX specs.
*   `docs/README_FOLD_GROVER.md`: This journal.

### Modified Files
*   `MainActivity.kt`: Root orchestration.
*   `app/build.gradle.kts`: Dependency implementation.
*   `gradle/libs.versions.toml`: Version catalog updates.

## Architectural Flow
`WindowPosture` → `ElstaruLayoutMode` → `GroverViewModel (State)` → `PosturedLayout` → `BILDIGO Renderer`
