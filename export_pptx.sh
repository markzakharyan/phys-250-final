#!/usr/bin/env bash
set -euo pipefail

export PATH="/Library/TeX/texbin:$PATH"

# Absolute project root
PROJECT_ROOT="/Users/space/Desktop/phys250"
cd "$PROJECT_ROOT"

OUTPUT="GraphenePNJunction_Presentation.pptx"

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

# Ensure slides JSON exists; render if missing at highest quality (1920x1080 @ 60fps)
MISSING_SLIDES=false
for slide in "${SLIDES[@]}"; do
    if [ ! -f "$PROJECT_ROOT/slides/$slide.json" ]; then
        MISSING_SLIDES=true
        break
    fi
done

if [ "$MISSING_SLIDES" = true ]; then
    echo "Rendering missing slides at high quality..."
    
    # Render Cairo scenes
    uv run manim -qh "$PROJECT_ROOT/main.py" \
        TitleSlide WhyGraphene RealDevicePhoto TransportComparison PnInterfaceMath \
        TheMeasurement TheShowdown WhyBallisticWins MagneticFieldDependence ThankYou
    
    # Render OpenGL scene
    uv run manim -qh --renderer=opengl "$PROJECT_ROOT/main.py" DeviceFabrication
fi

# Convert slides to PPTX with 1920x1080 resolution (matching render quality)
uv run manim-slides convert --to pptx -cwidth=1920 -cheight=1080 "${SLIDES[@]}" "$OUTPUT"

echo "Wrote $OUTPUT"

