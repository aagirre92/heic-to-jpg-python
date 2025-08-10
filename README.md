# HEIC to PNG Converter

A high-performance Python application with a Spanish GUI interface for converting HEIC images to PNG format. Features parallel processing for fast conversions and is designed to be accessible for non-technical users with an intuitive file selection interface and automatic output management.

## Features

- **⚡ Parallel Processing**: Uses ThreadPoolExecutor for fast multi-threaded conversions
- **🇪🇸 Spanish GUI Interface**: All dialogs and messages in Spanish for easy use by Spanish speakers
- **📁 Interactive File Selection**: Select specific HEIC files using a graphical file dialog
- **🎯 Selective Conversion**: Choose individual files instead of converting entire folders
- **🗂️ Automatic Output Management**: Creates unique output folders on the desktop with UUID naming (e.g., `output_5ec22271`)
- **📊 Visual Feedback**: 
  - Console output shows conversion progress and thread usage
  - Completion dialog with conversion summary
  - "Abrir Carpeta" button to instantly open the output folder
- **📦 Standalone Executable**: Can be built as a single .exe file for easy distribution

## Performance

- **Multi-threading**: Automatically uses optimal number of threads (up to 8) based on CPU cores and file count
- **Parallel Processing**: Multiple images converted simultaneously for significant speed improvements
- **Thread Safety**: Each conversion task runs independently for maximum efficiency
- **Smart Threading**: Adapts thread count based on workload size

## Screenshots & User Experience

### For Spanish Speakers:
- File dialog: "Selecciona las imágenes HEIC para convertir"
- Completion message: "¡Conversión completada!"
- Buttons: "Abrir Carpeta" (opens output folder) and "Cerrar" (close)
- Error handling in Spanish

## Usage

### Option 1: Run Python Script
```bash
uv run main.py
```

### Option 2: Use Executable (Recommended for End Users)
1. Build the executable:
   ```bash
   uv run build_exe.py
   ```
2. Share the generated `dist/HEIC_to_PNG_Converter.exe` file
3. Double-click to run (no Python installation required)

## How It Works

1. **File Selection**: GUI dialog opens for selecting HEIC files
2. **Automatic Processing**: Selected files are converted to PNG format
3. **Output Management**: Creates a new folder on desktop with format `output_<uuid>`
4. **Completion Dialog**: Shows results with option to open output folder immediately
5. **Easy Access**: One-click access to converted files

## Requirements

- Python 3.11+
- pillow-heif
- pillow
- tkinter (usually included with Python)
- pyinstaller (for building executable)
- concurrent.futures (included in Python standard library)

## Installation

The project uses `uv` for dependency management:

```bash
# Install dependencies
uv sync

# Add PyInstaller for executable creation
uv add pyinstaller
```

## Building Executable

To create a standalone .exe file:

```bash
# Build the executable
uv run build_exe.py

# Output will be in dist/HEIC_to_PNG_Converter.exe
```

### Executable Features:
- **Single File**: ~25MB standalone executable
- **No Installation**: Just double-click to run
- **Self-Contained**: All dependencies included
- **Cross-Machine**: Works on any Windows computer
- **GUI Only**: No console window (clean user experience)
- **⚡ Parallel Processing**: Multi-threaded conversions for speed

## Project Structure

```
heic-to-jpg-python/
├── main.py                    # Main application with GUI
├── build_exe.py              # Executable builder script
├── INSTRUCCIONES.md           # Spanish instructions for end users
├── README.md                  # This file
├── pyproject.toml            # Dependencies
├── input_folder/             # Sample input files
├── output_folder/            # Sample output (legacy)
└── dist/                     # Generated executable
    └── HEIC_to_PNG_Converter.exe
```

## For Developers

- Code and comments are in English
- GUI messages are in Spanish for end-user accessibility
- Uses tkinter for cross-platform GUI compatibility
- UUID-based output folders prevent naming conflicts
- Error handling with user-friendly Spanish messages

## For End Users (Spanish Speakers)

See `INSTRUCCIONES.md` for detailed Spanish instructions on using the executable.