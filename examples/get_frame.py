from PIL import Image
from device_frames_core import get_frame_image

frame = get_frame_image(device="17 Pro Max", variation="Cosmic Orange", category="iOS")
frame.save("output/frame.png")
print("Saved frame image to output/frame.png")
