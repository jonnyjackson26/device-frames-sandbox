from device_frames_core import list_devices
from pprint import pformat

devices = list_devices()
for device in devices:
    print(pformat(device, width=100, compact=True))
print(f"Total: {len(devices)}\n")
