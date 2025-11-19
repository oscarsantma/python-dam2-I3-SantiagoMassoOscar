import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
from pathlib import Path
import gzip

# Categorías de organización
CATEGORIES = {
    'Imágenes': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Vídeos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
    'Música': ['.mp3', '.wav', '.flac', '.aac'],
    'Archivos comprimidos': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Otros': []
}

def organize_folder(folder_path):
    folder = Path(folder_path)
    if not folder.exists():
        raise FileNotFoundError(f"La carpeta '{folder_path}' no existe.")

    # Crear carpetas de categorías
    for category in CATEGORIES:
        (folder / category).mkdir(exist_ok=True)

    # Recorrer archivos
    for file in folder.iterdir():

        # Ignorar carpetas, archivos ocultos y desktop.ini
        if not file.is_file():
            continue
        if file.name.startswith(".") or file.name.lower() == "desktop.ini":
            continue

        moved = False

        for category, extensions in CATEGORIES.items():
            if file.suffix.lower() in extensions:
                dest = folder / category / file.name
                
                # Evitar sobrescrituras
                if dest.exists():
                    dest = dest.with_stem(dest.stem + "_copy")

                shutil.move(str(file), str(dest))
                moved = True
                break

        if not moved:
            dest = folder / 'Otros' / file.name
            if dest.exists():
                dest = dest.with_stem(dest.stem + "_copy")
            shutil.move(str(file), str(dest))

    return "¡Organización completada!"

#Isma
def comprimir_archivo(ruta_archivo):
    """Comprime el archivo de la ruta seleccionada."""
    archivo = Path(ruta_archivo)
    archivo_gz = Path(ruta_archivo+".gz")
    if not archivo.exists():
        raise FileNotFoundError(f"La carpeta '{ruta_archivo}' no existe.")
    with open(archivo, 'rb') as f_in:
        with gzip.open(archivo_gz, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)


class FolderWizardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FolderWizard - Organizador de Archivos")
        self.root.geometry("400x300")  # Se aumentó para que quepan más botones

        self.label = tk.Label(root, text="Selecciona una carpeta para organizar:", font=("Arial", 12))
        self.label.pack(pady=20)

        self.select_button = tk.Button(root, text="Seleccionar Carpeta", command=self.select_folder)
        self.select_button.pack(pady=10)

        self.organize_button = tk.Button(root, text="Organizar Archivos", command=self.organize_files)
        self.organize_button.pack(pady=10)

        #Isma
        self.boton_comprimir = tk.Button(root, text="Comprimir un archivo", command=self.comprimir_carpeta)
        self.boton_comprimir.pack(pady=10)

        # Oscar santiago (Contar archivos)
        self.boton_contar_archivos = tk.Button(root, text="Contar Archivos", command=self.count_files)
        self.boton_contar_archivos.pack(pady=10)

        # Contar carpetas Oscar Cruz
        self.boton_contar_carpetas = tk.Button(root, text="Contar Carpetas", command=self.contar_carpetas)
        self.boton_contar_carpetas.pack(pady=10)

        self.folder_path = None

    def select_folder(self):
        self.folder_path = filedialog.askdirectory()
        if self.folder_path:
            messagebox.showinfo("Carpeta seleccionada", f"Has seleccionado: {self.folder_path}")

    def organize_files(self):
        if not self.folder_path:
            messagebox.showwarning("Advertencia", "Primero selecciona una carpeta.")
            return
        try:
            result = organize_folder(self.folder_path)
            messagebox.showinfo("Éxito", result)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    #Isma
    def comprimir_carpeta(self):
        if not self.folder_path:
            messagebox.showwarning("Advertencia", "Primero selecciona una carpeta.")
            return
        try:
            result = comprimir_archivo(self.folder_path)
            messagebox.showinfo("Éxito", result)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    # Oscar santiago (Contar archivos)
    def count_files(self):
        if not self.folder_path:
            messagebox.showwarning("Advertencia", "Primero selecciona una carpeta.")
            return
        
        num = len([f for f in Path(self.folder_path).iterdir() if f.is_file()])
        
        messagebox.showinfo("Archivos Encontrados", f"Hay {num} archivos en esta carpeta.")

    # Contar carpetas Oscar Cruz
    def contar_carpetas(self):
        if not self.folder_path:
            messagebox.showwarning("Advertencia", "Primero selecciona una carpeta.")
            return
        num = len([f for f in Path(self.folder_path).iterdir() if f.is_dir()])
        messagebox.showinfo("Carpetas Encontradas", f"Hay {num} carpetas en esta carpeta.")

if __name__ == "__main__":
    root = tk.Tk()
    app = FolderWizardApp(root)
    root.mainloop()
