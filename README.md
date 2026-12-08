# Virtual Oscilloscope

A two-channel virtual oscilloscope display developed in Python with **NumPy** and **Matplotlib**. This repository contains the English-language **Week 7 display prototype**. It generates demonstration signals and provides interactive visualization, triggering, cursor measurements, XY mode, channel positioning, and PNG/CSV export.

> **Project status:** This is the display module and its working demonstration application. Integration with the team's signal generator, external user interface, and automatic measurement modules is planned separately. The current interface uses Matplotlib widgets, not a separate Tkinter application.

## Features

- **Two channels (CH1 / CH2):** Plot and independently show or hide waveforms.
- **Volt/Div and Time/Div:** Adjust the vertical and horizontal viewing scales.
- **Cursor measurements:** Select a channel and measure time and voltage differences between cursor positions.
- **Trigger controls:** Select CH1 or CH2, rising or falling edge, threshold, and trigger enabled/disabled.
- **Time / XY mode:** Switch between time-domain waveforms and a Lissajous display (CH1 on X, CH2 on Y).
- **Channel Position:** Move CH1 and CH2 traces vertically in Time mode without modifying the underlying signal values.
- **AUTO V/DIV:** Choose a vertical scale for the visible signals.
- **Save PNG:** Export the current oscilloscope figure, including its controls.
- **Save CSV:** Export raw signal samples for the visible time interval, or the XY samples in XY mode.

## Requirements

- Python 3
- NumPy
- Matplotlib

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

On Windows, you can use `py` instead of `python`:

```powershell
py -m pip install -r requirements.txt
```

## Run

From the folder containing the Python files, run:

```bash
python display_test_week7.py
```

On Windows:

```powershell
py display_test_week7.py
```

The demo creates two sample waveforms: CH1 is a 50 Hz sine wave with 5 V amplitude, and CH2 is a 100 Hz sine wave with 3 V amplitude and a 45-degree phase offset. The application opens an interactive Matplotlib window.

## Project files

```text
virtual_oscilloscope/
├── display_test_week7.py      # Main runnable display demo
├── oscilloscope_display.py    # Waveform display, scaling, channel visibility
├── cursor_measurement.py      # Interactive cursor measurements
├── trigger_control.py        # Trigger selection and time alignment
├── xy_mode.py                 # Time / XY switching and Lissajous curves
├── channel_position.py        # Trace position and AUTO V/DIV
├── export_manager.py          # PNG and CSV export
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

`display_test_week7.py` is the **entry point for the current display demonstration**. The other six Python files are reusable modules. Earlier weekly demo files are not required to run Week 7.

## How to use

1. Run `display_test_week7.py`.
2. Use **Volt/Div** and **Time/Div** to adjust the view.
3. Toggle CH1 / CH2 visibility and select trigger source, edge, and threshold.
4. Use the **CH1 Position** and **CH2 Position** sliders to move the traces in Time mode. Select **AUTO V/DIV** to calculate a suitable vertical scale.
5. Use the cursor controls to make manual measurements, or switch to **XY** mode to view a Lissajous curve.
6. Click **Save PNG** or **Save CSV** to export the current view or its data.

## Exported files

Saved files are written automatically to an `exports/` directory next to `export_manager.py`.

- **PNG:** Captures the current Matplotlib figure. File names include a timestamp to avoid overwriting earlier exports.
- **CSV in Time mode:** Contains `time_s` plus `CH1_V` and/or `CH2_V` for visible channels, restricted to the currently displayed time interval.
- **CSV in XY mode:** Contains `time_s`, `CH1_X_V`, and `CH2_Y_V` for the samples used by the XY plot. Both channels must be enabled.

**Important:** Channel Position changes only the *displayed location* of a waveform; the exported CSV contains its original physical voltage values. The demo's XY mode uses the first 40 ms of samples.

## Notes for contributors

- The user interface, Python identifiers, and visible error messages use **English**. Source-code comments may remain in **Turkish** for study purposes.
- Keep all six reusable modules beside `display_test_week7.py` so local imports resolve correctly.
- Do not commit generated `__pycache__/`, virtual environments, or routine `exports/` files.
- Before integrating teammates' modules, preserve this Week 7 demo as a tested reference implementation.

## License

No license is specified in this repository. Add a license file if the team decides to distribute the project under an open-source license.
