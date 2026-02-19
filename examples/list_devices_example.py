from device_frames_core import list_devices
from pprint import pformat

devices = list_devices()
for item in devices:
    print(pformat(item, width=100, compact=True))
print(f"Total: {len(devices)}\n")
