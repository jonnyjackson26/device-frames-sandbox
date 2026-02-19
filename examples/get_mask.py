from PIL import Image
from device_frames_core import get_mask_image


def get_mask(device: str, variation: str, category: str | None = None) -> Image.Image:
	return get_mask_image(device=device, variation=variation, category=category)


if __name__ == "__main__":
	mask = get_mask(device="17 Pro Max", variation="Cosmic Orange", category="iOS")
	mask.save("output/mask.png")
	print("Saved mask image to output/mask.png")
