from PIL import Image
from device_frames_core import get_mask_image

mask = get_mask_image(device="17 Pro Max", variation="Cosmic Orange", category="iOS")
mask.save("output/mask.png")
print("Saved mask image to output/mask.png")
