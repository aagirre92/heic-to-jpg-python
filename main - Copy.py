import os
import uuid
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox
import subprocess
from PIL import Image
from pillow_heif import register_heif_opener

# Register HEIC opener
register_heif_opener()

def select_heic_files():
    """Open file dialog to select HEIC files"""
    # Open file dialog to select multiple HEIC files
    file_paths = filedialog.askopenfilenames(
        title="Selecciona las imágenes HEIC para convertir",
        filetypes=[("Archivos HEIC", "*.heic"), ("Todos los archivos", "*.*")],
        multiple=True
    )
    
    return file_paths

def create_output_folder():
    """Create a unique output folder on the desktop"""
    # Get the desktop path
    desktop_path = Path.home() / "Desktop"
    
    # Generate a unique folder name with UUID
    folder_name = f"output_{uuid.uuid4().hex[:8]}"
    output_folder = desktop_path / folder_name
    
    # Create the output folder
    output_folder.mkdir(parents=True, exist_ok=True)
    
    return output_folder

def show_completion_dialog(converted_count, failed_files, output_folder):
    """Show completion dialog with option to open output folder"""
    dialog = tk.Toplevel()
    dialog.title("Conversión Completada")
    dialog.geometry("400x250")
    dialog.resizable(False, False)
    dialog.grab_set()  # Make dialog modal
    
    # Force dialog to front and prevent minimizing
    dialog.lift()  # Bring to front
    dialog.attributes("-topmost", True)  # Stay on top
    dialog.focus_force()  # Force focus
    dialog.attributes("-topmost", False)  # Remove topmost after focusing
    
    # Center the dialog
    dialog.update_idletasks()
    x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
    y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
    dialog.geometry(f"+{x}+{y}")
    
    # Create message text
    message = f"¡Conversión completada!\n\n"
    message += f"Archivos convertidos exitosamente: {converted_count}\n"
    if failed_files:
        message += f"Archivos que fallaron: {len(failed_files)}\n"
        message += f"Archivos con error: {', '.join(failed_files)}\n"
    message += f"\nCarpeta de salida:\n{output_folder}"
    
    # Message label
    msg_label = tk.Label(dialog, text=message, justify=tk.LEFT, wraplength=350, padx=20, pady=20)
    msg_label.pack(expand=True, fill=tk.BOTH)
    
    # Button frame
    button_frame = tk.Frame(dialog)
    button_frame.pack(pady=10)
    
    def open_folder():
        """Open the output folder in Windows Explorer"""
        try:
            os.startfile(output_folder)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la carpeta: {e}")
    
    def close_dialog():
        """Close the dialog"""
        dialog.destroy()
    
    # Buttons
    open_btn = tk.Button(button_frame, text="Abrir Carpeta", command=open_folder, 
                        bg="#4CAF50", fg="white", padx=20, pady=5)
    open_btn.pack(side=tk.LEFT, padx=10)
    
    close_btn = tk.Button(button_frame, text="Cerrar", command=close_dialog, 
                         padx=20, pady=5)
    close_btn.pack(side=tk.LEFT, padx=10)
    
    # Make the dialog wait for user interaction
    dialog.wait_window()

def convert_heic_to_png(selected_files):
    """Convert selected HEIC files to PNG"""
    if not selected_files:
        messagebox.showinfo("Sin archivos seleccionados", "No se seleccionaron archivos HEIC para convertir.")
        return
    
    # Create output folder
    output_folder = create_output_folder()
    
    converted_count = 0
    failed_files = []
    
    print(f"Converting {len(selected_files)} files to PNG...")
    print(f"Output folder: {output_folder}")
    
    for file_path in selected_files:
        try:
            with Image.open(file_path) as img:
                # Create output filename
                file_stem = Path(file_path).stem
                png_path = output_folder / f"{file_stem}.png"
                
                # Save as PNG
                img.save(png_path, "PNG")
                print(f"✓ Converted {Path(file_path).name} to {png_path.name}")
                converted_count += 1
                
        except Exception as e:
            failed_files.append(Path(file_path).name)
            print(f"✗ Failed to convert {Path(file_path).name}: {e}")
    
    # Show completion dialog with folder open option
    show_completion_dialog(converted_count, failed_files, output_folder)

def main():
    """Main function to run the HEIC to PNG converter"""
    print("HEIC to PNG Converter")
    print("====================")
    
    # Create a temporary root window for proper dialog management
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    # Select HEIC files
    selected_files = select_heic_files()
    
    if selected_files:
        print(f"Selected {len(selected_files)} files for conversion:")
        for file_path in selected_files:
            print(f"  - {Path(file_path).name}")
        
        # Convert the files
        convert_heic_to_png(selected_files)
    else:
        print("No files selected. Exiting.")
    
    # Clean up the root window
    root.destroy()

if __name__ == "__main__":
    main()
