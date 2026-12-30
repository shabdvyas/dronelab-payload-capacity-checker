# DroneLab Payload Capacity Checker

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Check payload capacity against MTOW, thrust margin and regulatory weight classes.

## Features

- Maximum payload from MTOW and from thrust-to-weight limits
- Binding-constraint detection (structure vs thrust vs battery)
- All-up weight and hover throttle at the requested payload
- India-style weight class lookup (nano/micro/small/medium)
- Go / no-go verdict with safety margin in kilograms

## How to run

```bash
python3 dronelab_payload_capacity_checker.py
```

No external dependencies — Python 3 standard library only. The script runs a built-in demo and prints its results.

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
