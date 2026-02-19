from pathlib import Path
from device_frames_core import apply_frame

apply_frame(
    screenshot_path=Path("iphone.PNG"),
    category="iOS",
    device="16 Pro Max",
    variation="Black Titanium",
    output_path=Path("output/framed.png"),
)