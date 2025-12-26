#!/usr/bin/env bash
set -euo pipefail

export PATH="/Library/TeX/texbin:$PATH"

# Absolute project root
PROJECT_ROOT="/Users/space/Desktop/phys250"
cd "$PROJECT_ROOT"

# List of all slides in presentation order
SLIDES=(
    "TitleSlide"
    "WhyGraphene"
    "DeviceFabrication"
    "RealDevicePhoto"
    "TransportComparison"
    "PnInterfaceMath"
    "TheMeasurement"
    "TheShowdown"
    "WhyBallisticWins"
    "MagneticFieldDependence"
    "ThankYou"
)

# Clear old slide slices/config to avoid stale assets in the presenter
for slide in "${SLIDES[@]}"; do
    rm -rf "$PROJECT_ROOT/slides/files/$slide" || true
    rm -f "$PROJECT_ROOT/slides/$slide.json" || true
done

# Always (re)render before presenting so code changes are visible (force no cache)
# Check for --release flag for highest quality
if [[ " $* " =~ " --release " ]]; then
    # Highest quality (1080p @ 60fps)
    QUALITY_FLAG="-qh"
else
    # Default: medium quality (1080p @ 30fps)
    QUALITY_FLAG="-qm"
fi

# Render Cairo scenes (all except DeviceFabrication)
uv run manim "$QUALITY_FLAG" "$PROJECT_ROOT/main.py" \
    TitleSlide WhyGraphene RealDevicePhoto TransportComparison PnInterfaceMath \
    TheMeasurement TheShowdown WhyBallisticWins MagneticFieldDependence ThankYou

# Render OpenGL scene separately
uv run manim "$QUALITY_FLAG" --renderer=opengl "$PROJECT_ROOT/main.py" DeviceFabrication

# Present slides (defaults to folder ./slides)
# Filter out --release flag from arguments passed to present
HAS_ARGS=false
FILTERED_ARGS=()
for arg in "$@"; do
    if [[ "$arg" != "--release" ]]; then
        FILTERED_ARGS+=("$arg")
        HAS_ARGS=true
    fi
done

# Pass filtered args only if any exist (prevents unbound variable error with set -u)
if [ "$HAS_ARGS" = true ]; then
    uv run manim-slides "${SLIDES[@]}" "${FILTERED_ARGS[@]}"
else
    uv run manim-slides "${SLIDES[@]}"
fi

