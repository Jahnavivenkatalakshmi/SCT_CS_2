import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import random

class ImageEncryptorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryption Tool with Decryption")

        self.original_image = None
        self.processed_image = None
        self.swap_history = []

        # GUI Elements
        self.canvas = tk.Label(root)
        self.canvas.pack(padx=10, pady=10)

        self.method_var = tk.StringVar(value="Swap")
        tk.OptionMenu(root, self.method_var, "Swap", "Math", "Both").pack(pady=5)

        tk.Button(root, text="Load Image", command=self.load_image).pack(pady=5)
        tk.Button(root, text="Encrypt Image", command=self.encrypt_and_display).pack(pady=5)
        tk.Button(root, text="Decrypt Image", command=self.decrypt_and_display).pack(pady=5)
        tk.Button(root, text="Save Result", command=self.save_image).pack(pady=5)

    # Load image
    def load_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
        if file_path:
            self.original_image = Image.open(file_path).convert("RGB")
            self.processed_image = self.original_image.copy()
            self.swap_history = []
            self.display_image(self.original_image)

    # Encrypt
    def encrypt_and_display(self):
        if self.original_image:
            method = self.method_var.get()
            self.processed_image, self.swap_history = self.encrypt_image(self.original_image.copy(), method)
            self.display_image(self.processed_image)
        else:
            messagebox.showwarning("Warning", "Please load an image first.")

    # Decrypt
    def decrypt_and_display(self):
        if self.processed_image:
            method = self.method_var.get()
            decrypted_image = self.decrypt_image(self.processed_image.copy(), method, self.swap_history)
            self.display_image(decrypted_image)
            self.processed_image = decrypted_image
        else:
            messagebox.showwarning("Warning", "No image to decrypt.")

    # Save
    def save_image(self):
        if self.processed_image:
            file_path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                                     filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png")])
            if file_path:
                self.processed_image.save(file_path)
                messagebox.showinfo("Success", "Image saved successfully.")
        else:
            messagebox.showwarning("Warning", "No image to save.")

    # Display
    def display_image(self, image):
        image_resized = image.copy()
        image_resized.thumbnail((300, 300))
        tk_image = ImageTk.PhotoImage(image_resized)
        self.canvas.config(image=tk_image)
        self.canvas.image = tk_image

    # Encryption Logic
    def encrypt_image(self, image, method):
        pixels = list(image.getdata())
        width, height = image.size
        swaps = []

        if method in ["Math", "Both"]:
            pixels = [(255 - r, 255 - g, 255 - b) for r, g, b in pixels]

        if method in ["Swap", "Both"]:
            for _ in range(len(pixels) // 2):
                i = random.randint(0, len(pixels) - 1)
                j = random.randint(0, len(pixels) - 1)
                pixels[i], pixels[j] = pixels[j], pixels[i]
                swaps.append((i, j))

        encrypted_img = Image.new("RGB", (width, height))
        encrypted_img.putdata(pixels)
        return encrypted_img, swaps

    # Decryption Logic
    def decrypt_image(self, image, method, swaps):
        pixels = list(image.getdata())

        if method in ["Swap", "Both"]:
            for i, j in reversed(swaps):
                pixels[i], pixels[j] = pixels[j], pixels[i]

        if method in ["Math", "Both"]:
            pixels = [(255 - r, 255 - g, 255 - b) for r, g, b in pixels]

        decrypted_img = Image.new("RGB", image.size)
        decrypted_img.putdata(pixels)
        return decrypted_img


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEncryptorApp(root)
    root.mainloop()
