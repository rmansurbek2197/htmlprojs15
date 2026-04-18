from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog

class RasmGalereya:
    def __init__(self, root):
        self.root = root
        self.rasmlar = []
        self.rasm_uzunligi = 0
        self.frame = tk.Frame(self.root)
        self.frame.pack()

    def qo_sh(self):
        self.rasm_uzunligi = 6
        for i in range(self.rasm_uzunligi):
            rasm_frame = tk.Frame(self.frame)
            rasm_frame.pack(side=tk.LEFT)
            rasm = Image.open(f'rasm_{i+1}.jpg')
            rasm_tk = ImageTk.PhotoImage(rasm)
            self.rasmlar.append(rasm_tk)
            label = tk.Label(rasm_frame, image=rasm_tk)
            label.pack()
            caption_label = tk.Label(rasm_frame, text=f'Rasm {i+1} Caption')
            caption_label.pack()

root = tk.Tk()
rasm_galereya = RasmGalereya(root)
rasm_galereya.qo_sh()
root.mainloop()