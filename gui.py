import tkinter as tk
from tkinter import messagebox
import random
import json
import webbrowser  # Permite abrir links en el navegador web por defecto

# --- LÓGICA DE DATOS ---

def cargar_peliculas():
    try:
        with open("peliculas.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

# Guardamos la película seleccionada actualmente para poder usar su ID después
pelicula_actual = None

# --- FUNCIONALIDAD DE LA VENTANA ---

def mostrar_nueva_recomendacion():
    global pelicula_actual
    
    peliculas = cargar_peliculas()
    if not peliculas:
        messagebox.showerror("Error", "No se encontró el archivo peliculas.json o está vacío.")
        return

    # Elegimos una peli al azar del JSON
    pelicula_actual = random.choice(peliculas)
    
    titulo = pelicula_actual.get("title", "Título desconocido")
    puesto = pelicula_actual.get("rank", "N/A")
    
    # Actualizamos los textos en la interfaz
    lbl_titulo.config(text=titulo)
    lbl_info.config(text=f"Puesto en el Top: #{puesto}")
    
    # Activamos el botón de IMDb ya que ahora tenemos una película cargada
    btn_imdb.config(state="normal", bg="#F5C518", fg="#000000")

def abrir_imdb():
    global pelicula_actual
    if pelicula_actual:
        imdb_id = pelicula_actual.get("id")
        if imdb_id:
            # Construimos la URL oficial de IMDb con el ID de tu JSON
            url = f"https://www.imdb.com/title/{imdb_id}/"
            webbrowser.open(url)
        else:
            messagebox.showwarning("Aviso", "Esta película no tiene un ID de IMDb registrado.")

# --- DISEÑO DE LA INTERFAZ ---

ventana = tk.Tk()
ventana.title("Recomendador de Películas")
ventana.geometry("500x400")
ventana.configure(bg="#121212")

# Título de la app
lbl_header = tk.Label(ventana, text="🎬 CINE AZAR", font=("Helvetica", 18, "bold"), fg="#E50914", bg="#121212")
lbl_header.pack(pady=15)

# Contenedor para la info de la película
frame_peli = tk.Frame(ventana, bg="#1E1E1E", bd=1, relief="flat")
frame_peli.pack(padx=20, pady=10, fill="both", expand=True)

# Título de la película recomendada
lbl_titulo = tk.Label(frame_peli, text="Hacé clic en el botón de abajo", font=("Helvetica", 14, "bold"), fg="#FFFFFF", bg="#1E1E1E", wraplength=400)
lbl_titulo.pack(pady=(30, 5))

# Año / Género o Puesto
lbl_info = tk.Label(frame_peli, text="Te recomendaremos una joya del cine", font=("Helvetica", 10), fg="#AAAAAA", bg="#1E1E1E")
lbl_info.pack(pady=10)

# Botón amarillo estilo IMDb (empieza desactivado hasta que se recomiende una peli)
btn_imdb = tk.Button(frame_peli, text="Ver ficha en IMDb ↗", font=("Helvetica", 9, "bold"), bg="#333333", fg="#666666", state="disabled", bd=0, padx=10, pady=5, command=abrir_imdb)
btn_imdb.pack(pady=15)

# Botón de acción principal (rojo Netflix)
btn_recomendar = tk.Button(ventana, text="¿Qué miramos hoy?", font=("Helvetica", 11, "bold"), fg="#FFFFFF", bg="#E50914", activebackground="#B80710", activeforeground="#FFFFFF", bd=0, padx=20, pady=10, command=mostrar_nueva_recomendacion)
btn_recomendar.pack(pady=20)

# Iniciar la interfaz
ventana.mainloop()