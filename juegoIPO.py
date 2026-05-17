import customtkinter as ctk
from PIL import Image
import os
import pygame 

try:
    pygame.mixer.init()
except:
    pass

# --- CONFIGURACIÓN DEL JUEGO ---
PREGUNTAS = [
    {
        "accion": "Hacer un regalo",
        "imagen": "regalo.png", 
        "correcta": "BIEN"
    },
    {
        "accion": "Coger algo sin permiso",
        "imagen": "robar.png", 
        "correcta": "MAL"
    },
    {
        "accion": "Compartir con los demás",
        "imagen": "compartir.png", 
        "correcta": "BIEN"
    },
    {
        "accion": "Pelearse con alguien",
        "imagen": "pelear.png", 
        "correcta": "MAL"
    },
    {
        "accion": "Ayudar a poner la mesa",
        "imagen": "recoger.png", 
        "correcta": "BIEN"
    },
    {
        "accion": "Lavarse las manos",
        "imagen": "manos.png", 
        "correcta": "BIEN"
    },
    {
        "accion": "Dejar el grifo abierto",
        "imagen": "grifo.png", 
        "correcta": "MAL"
    },
    {
        "accion": "No comer la comida",
        "imagen": "comer.png", 
        "correcta": "MAL"
    },
    {
        "accion": "Irse a dormir pronto",
        "imagen": "dormir.png", 
        "correcta": "BIEN"
    },
    {
        "accion": "Tirar la basura fuera de la papelera",
        "imagen": "basura.png", 
        "correcta": "MAL"
    }
]

class JuegoUsabilidad(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("¿Está bien o está mal?")
        
        # --- ADAPTACIÓN A PANTALLA ---
        ancho = self.winfo_screenwidth()
        alto = self.winfo_screenheight()
        self.geometry(f"{ancho}x{alto}")
        
        try:
            self.state('zoomed')
        except:
            pass
        
        self.pregunta_actual = 0
        self.mostrar_inicio()

    def limpiar_pantalla(self):
        for widget in self.winfo_children():
            widget.destroy()
            
    def reproducir_sonido(self, archivo):
        try:
            ruta_base = os.path.dirname(os.path.abspath(__file__))
            ruta_completa = os.path.join(ruta_base, archivo)
            sonido = pygame.mixer.Sound(ruta_completa)
            sonido.play()
        except Exception as e:
            pass

    def crear_boton_salir(self):
        btn_salir = ctk.CTkButton(self, text="SALIR DEL JUEGO", fg_color="#FFFFFF", text_color="black", hover_color="#f0f0f0", 
                                  font=("Open Sans", 16, "bold"), width=120, command=self.destroy)
        btn_salir.place(relx=0.05, rely=0.95, anchor="sw")
        
    def crear_boton_pausa(self):
        btn_pausa = ctk.CTkButton(self, text="II PAUSA", fg_color="#9E9E9E", text_color="white", hover_color="#757575", 
                                  font=("Open Sans", 16, "bold"), width=100, command=self.mostrar_pausa)
        btn_pausa.place(relx=0.05, rely=0.05, anchor="nw")

    # --- NUEVA FUNCIÓN DE PAUSA INTEGRADA EN LA PANTALLA ---
    def mostrar_pausa(self):
        # Creamos una capa negra muy oscura que cubre el 100% de la ventana actual
        self.capa_pausa = ctk.CTkFrame(self, fg_color="#1A1A1A") 
        self.capa_pausa.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        # Contenedor central para alinear el contenido perfectamente
        frame_centro_pausa = ctk.CTkFrame(self.capa_pausa, fg_color="transparent")
        frame_centro_pausa.place(relx=0.5, rely=0.5, anchor="center")
        
        # Título en letras blancas con la fuente Horizon
        lbl = ctk.CTkLabel(frame_centro_pausa, text="JUEGO PAUSADO", font=("Horizon", 60, "bold"), text_color="white")
        lbl.pack(pady=40)
        
        # Botón de despausar en color blanco justo debajo
        btn_volver = ctk.CTkButton(frame_centro_pausa, text="VOLVER AL JUEGO", font=("Open Sans", 24, "bold"), 
                                   fg_color="#FFFFFF", text_color="black", hover_color="#e0e0e0", 
                                   height=80, width=350, command=self.capa_pausa.destroy)
        btn_volver.pack(pady=10)

    def cargar_imagen(self, nombre_archivo, tamano=(300, 300)):
        try:
            ruta_base = os.path.dirname(os.path.abspath(__file__))
            ruta_completa = os.path.join(ruta_base, nombre_archivo)
            img = Image.open(ruta_completa)
            return ctk.CTkImage(light_image=img, dark_image=img, size=tamano)
        except Exception as e:
            img = Image.new('RGB', tamano, color='#FFFFFF')
            return ctk.CTkImage(light_image=img, dark_image=img, size=tamano)

    # --- PANTALLA 1: INICIO ---
    def mostrar_inicio(self):
        self.configure(fg_color="#ffde59") 
        self.limpiar_pantalla()
        self.crear_boton_salir()
        
        frame_titulo = ctk.CTkFrame(self, fg_color="transparent")
        frame_titulo.pack(pady=(80, 20))
        fuente_titulo = ("Horizon", 70, "bold") 
        
        ctk.CTkLabel(frame_titulo, text="¿ESTÁ ", font=fuente_titulo, text_color="black").pack(side="left")
        ctk.CTkLabel(frame_titulo, text="BIEN", font=fuente_titulo, text_color="#4CAF50").pack(side="left")
        ctk.CTkLabel(frame_titulo, text=" O ESTÁ ", font=fuente_titulo, text_color="black").pack(side="left")
        ctk.CTkLabel(frame_titulo, text="MAL?", font=fuente_titulo, text_color="#F44336").pack(side="left")
        
        self.img_inicio = self.cargar_imagen("ninoexplicacionjuego.png", tamano=(800, 500)) 
        lbl_img = ctk.CTkLabel(self, text="", image=self.img_inicio)
        lbl_img.place(relx=0.35, rely=0.60, anchor="center") 
        
        btn_empezar = ctk.CTkButton(self, text="Ir al juego\npara empezar", font=("Open Sans", 28, "bold"), 
                                    fg_color="#ffbd59", text_color="black", hover_color="#e5a84f", height=100, width=320, 
                                    command=self.mostrar_pregunta)
        btn_empezar.place(relx=0.88, rely=0.80, anchor="center") 

    # --- PANTALLA 2: PREGUNTA ---
    def mostrar_pregunta(self):
        self.configure(fg_color="#ffde59") 
        self.limpiar_pantalla()
        
        self.crear_boton_salir()
        self.crear_boton_pausa()
        
        progreso = ctk.CTkLabel(self, text=f"Pregunta {self.pregunta_actual + 1} de {len(PREGUNTAS)}", font=("Open Sans", 20, "bold"), text_color="black")
        progreso.place(relx=0.95, rely=0.95, anchor="se")
        
        datos = PREGUNTAS[self.pregunta_actual]
        
        frame_titulo = ctk.CTkFrame(self, fg_color="transparent")
        frame_titulo.pack(pady=(40, 20))
        fuente_pregunta = ("Open Sans", 55, "bold")
        
        ctk.CTkLabel(frame_titulo, text=datos["accion"] + ", ¿está ", font=fuente_pregunta, text_color="black").pack(side="left")
        ctk.CTkLabel(frame_titulo, text="BIEN", font=fuente_pregunta, text_color="#4CAF50").pack(side="left")
        ctk.CTkLabel(frame_titulo, text=" o ", font=fuente_pregunta, text_color="black").pack(side="left")
        ctk.CTkLabel(frame_titulo, text="MAL?", font=fuente_pregunta, text_color="#F44336").pack(side="left")

        frame_contenido = ctk.CTkFrame(self, fg_color="transparent")
        frame_contenido.pack(expand=True, fill="both", padx=100, pady=(10, 80))
        
        frame_imagen = ctk.CTkFrame(frame_contenido, fg_color="transparent")
        frame_imagen.pack(side="left", expand=True)
        self.img_pregunta = self.cargar_imagen(datos["imagen"], tamano=(450, 450)) 
        lbl_img = ctk.CTkLabel(frame_imagen, text="", image=self.img_pregunta)
        lbl_img.pack()
        
        frame_botones = ctk.CTkFrame(frame_contenido, fg_color="transparent")
        frame_botones.pack(side="right", expand=True)
        
        btn_bien = ctk.CTkButton(frame_botones, text="👍 BIEN", font=("Open Sans", 45, "bold"), text_color="white",
                                 fg_color="#4CAF50", hover_color="#388E3C", width=350, height=120,
                                 command=lambda: self.comprobar_respuesta("BIEN"))
        btn_bien.pack(pady=(0, 25))
        
        btn_mal = ctk.CTkButton(frame_botones, text="👎 MAL", font=("Open Sans", 45, "bold"), text_color="white",
                                fg_color="#F44336", hover_color="#D32F2F", width=350, height=120,
                                command=lambda: self.comprobar_respuesta("MAL"))
        btn_mal.pack(pady=(25, 0))

    def comprobar_respuesta(self, respuesta_usuario):
        datos = PREGUNTAS[self.pregunta_actual]
        if respuesta_usuario == datos["correcta"]:
            self.mostrar_feedback(correcto=True)
        else:
            self.mostrar_feedback(correcto=False)

    # --- PANTALLAS 3 y 4: FEEDBACK CORRECTO / INCORRECTO ---
    def mostrar_feedback(self, correcto):
        self.limpiar_pantalla()
        self.crear_boton_salir()
        self.crear_boton_pausa()
        
        datos = PREGUNTAS[self.pregunta_actual]
        nombre_base = datos["imagen"].replace(".png", "")
        
        frame_titulo = ctk.CTkFrame(self, fg_color="transparent")
        frame_titulo.pack(pady=(80, 20))
        fuente_feedback = ("Open Sans", 70, "bold")
        
        if correcto:
            self.configure(fg_color="#7ed957") 
            self.reproducir_sonido("acierto.mp3")
            titulo_texto = "¡CORRECTO!"
            btn_texto = "Siguiente pregunta"
            cmd_accion = self.siguiente_pregunta
            archivo_imagen_feedback = f"{nombre_base}_b.png"
        else:
            self.configure(fg_color="#ff3131") 
            self.reproducir_sonido("fallo.mp3")
            titulo_texto = "¡INCORRECTO!"
            btn_texto = "Repetir pregunta"
            cmd_accion = self.mostrar_pregunta
            archivo_imagen_feedback = f"{nombre_base}_m.png"
            
        ctk.CTkLabel(frame_titulo, text=titulo_texto, font=fuente_feedback, text_color="white").pack()
        
        self.img_feedback = self.cargar_imagen(archivo_imagen_feedback, tamano=(800, 500)) 
        lbl_img = ctk.CTkLabel(self, text="", image=self.img_feedback)
        lbl_img.place(relx=0.35, rely=0.60, anchor="center")
        
        # MODIFICADO: El botón ahora es Naranja Pastel (#ffbd59) con texto negro
        btn_accion = ctk.CTkButton(self, text=btn_texto, font=("Open Sans", 28, "bold"), 
                                   fg_color="#ffbd59", text_color="black", hover_color="#e5a84f", height=100, width=320, 
                                   command=cmd_accion)
        btn_accion.place(relx=0.88, rely=0.80, anchor="center")

    # --- PANTALLA 5: FINAL DE ENHORABUENA ---
    def siguiente_pregunta(self):
        self.pregunta_actual += 1
        if self.pregunta_actual < len(PREGUNTAS):
            self.mostrar_pregunta()
        else:
            self.mostrar_final()

    def mostrar_final(self):
        self.configure(fg_color="#ffde59") 
        self.limpiar_pantalla()
        self.crear_boton_salir()
        
        frame_titulo = ctk.CTkFrame(self, fg_color="transparent")
        frame_titulo.pack(pady=(80, 20))
        fuente_titulo = ("Horizon", 70, "bold")
        
        # MODIFICADO: El título de "¡ENHORABUENA!" ahora es de color negro
        ctk.CTkLabel(frame_titulo, text="¡ENHORABUENA!", font=fuente_titulo, text_color="black").pack()
        
        self.img_final = self.cargar_imagen("finjuegonino.png", tamano=(800, 500)) 
        lbl_img = ctk.CTkLabel(self, text="", image=self.img_final)
        lbl_img.place(relx=0.35, rely=0.60, anchor="center") 
        
        btn_reiniciar = ctk.CTkButton(self, text="Comenzar de nuevo", font=("Open Sans", 28, "bold"), 
                                      fg_color="#ffbd59", text_color="black", hover_color="#e5a84f", height=100, width=320, 
                                      command=self.reiniciar_juego)
        btn_reiniciar.place(relx=0.88, rely=0.80, anchor="center")

    def reiniciar_juego(self):
        self.pregunta_actual = 0
        self.mostrar_inicio()

if __name__ == "__main__":
    app = JuegoUsabilidad()
    app.mainloop()