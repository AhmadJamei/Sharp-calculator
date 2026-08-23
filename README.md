markdown ![Screenshot](assets/screenshot.png)
# Sharp Compet QS-2130 Calculator (Tkinter)

A desktop calculator app built with Python's `tkinter`, styled to look like the
classic Sharp Compet QS-2130 calculator — dark rounded keys with shadows, a
digital seven-segment style display, thousands separators, and functional
memory/square-root keys.

## Features
- Two-operand calculation logic (type first number → operator → second number → `=`)
- Rounded, shadowed buttons drawn on `Canvas`
- Digital seven-segment display font (requires the DSEG7 font, see below)
- Thousands separators in the display (e.g. `12,345`)
- Working memory keys: `M+`, `M-`, `RM`, `CM`, `R·CI`
- Square root (`√`) and percent (`%`)
- Decorative multi-position slider switches (like the real hardware)
- Calculation logic fully decoupled from the GUI and covered by unit tests

## Requirements
- Python 3.8+
- `tkinter` (usually bundled with Python; on Linux you may need `sudo apt install python3-tk`)
- **Optional but recommended:** the [DSEG7 Classic](https://github.com/keshikan/DSEG) font,
  installed system-wide, for the authentic digital display look. Without it,
  the display falls back to a default system font.

## Run
```bash
python main.py
```

## Project structure
```
sharp-calculator/
├── main.py          # entry point
├── engine.py         # pure calculation logic (no tkinter — fully unit tested)
├── app.py             # GUI: wires the engine to the widgets
├── widgets.py           # reusable widgets: rounded Button, DualButton, ModeSwitch
├── display.py             # the digital display component
├── config.py               # colors, sizes, fonts
├── tests/
│   └── test_engine.py       # unit tests for engine.py
└── README.md
```

## Run the tests
```bash
python -m unittest discover -s tests -t .
```

## License
MIT — feel free to use and modify.
