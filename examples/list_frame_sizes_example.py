from device_frames_core import list_frame_sizes
from pprint import pformat

ios_devices = list_frame_sizes(category="iOS")
for item in ios_devices:
	print(pformat(item, width=100, compact=True))
print(f"Total: {len(ios_devices)}\n")



	


	