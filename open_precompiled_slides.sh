#!/bin/bash
set -e

PROJECT_ROOT="/Users/space/Desktop/phys250"
cd "$PROJECT_ROOT"

# Present slides without recompiling (uses existing slides/*.json files)
uv run manim-slides \
    TitleSlide \
    WhyGraphene \
    DeviceFabrication \
    RealDevicePhoto \
    TransportComparison \
    PnInterfaceMath \
    TheMeasurement \
    TheShowdown \
    WhyBallisticWins \
    MagneticFieldDependence \
    ThankYou \
    "$@"

