from PIL import Image
from device_frames_core import get_frame_image


def get_frame(device: str, variation: str, category: str | None = None) -> Image.Image:
	return get_frame_image(device=device, variation=variation, category=category)


if __name__ == "__main__":
	frame = get_frame(device="17 Pro Max", variation="Cosmic Orange", category="iOS")
	frame.save("output/frame.png")
	print("Saved frame image to output/frame.png")
