# filemeta

A lightweight Tkinter utility for inspecting basic metadata about a selected file or folder. It reads filesystem metadata only; it does not open file contents.

## Features

- File size, extension, MIME type, and basic access properties
- Creation time where supported (otherwise metadata-change time), plus modified and accessed timestamps
- Export the displayed metadata as JSON

## Requirements

Python 3.9 or newer with Tkinter available.

## Installation

Tkinter is included with most standard Python distributions. No third-party packages are required.

## Usage

```bash
python main.py
```

Choose a file or folder, inspect the displayed properties, and optionally export them as JSON.

## Migration note

This replaces the previous `zara` project with a local file-metadata inspector. Existing commits remain in history; previous releases, if any, are unchanged.

## Author

Astafofo — [GitHub](https://github.com/astafofo) · [Website](https://astafofo-site.vercel.app)
