import os
from tkinter import Tk, filedialog, simpledialog, messagebox
from PIL import Image

def resize_images():
    # Select images from device
    file_paths = filedialog.askopenfilenames(
        title="Select Images",
        filetypes=[("Image Files", "*.jpg;*.jpeg;*.png;*.webp")]
    )

    if not file_paths:
        messagebox.showwarning("No Selection", "No images selected!")
        return

    # Ask for width & height
    width = simpledialog.askinteger("Width", "Enter new width (px):")
    height = simpledialog.askinteger("Height", "Enter new height (px):")

    if not width or not height:
        messagebox.showerror("Error", "Width and height are required!")
        return

    # Ask output folder
    output_folder = filedialog.askdirectory(title="Select Output Folder")
    if not output_folder:
        messagebox.showerror("Error", "No output folder selected!")
        return

    # Process each image
    for file_path in file_paths:
        try:
            img = Image.open(file_path)
            img = img.resize((width, height), Image.Resampling.LANCZOS)

            # Save with same name in output folder
            base_name = os.path.basename(file_path)
            output_path = os.path.join(output_folder, base_name)
            img.save(output_path)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process {file_path}\n{e}")

    messagebox.showinfo("Done", f"Resized {len(file_paths)} images successfully!")

# GUI window
root = Tk()
root.withdraw()  # Hide main empty window

resize_images()
