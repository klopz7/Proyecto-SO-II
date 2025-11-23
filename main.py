import tkinter as tk
from tkinter import *
from tkinter import font
from tkinter import ttk
from tkinter import messagebox
import os
import time
from PIL import Image, ImageTk
import subprocess

# --- CONFIGURACIÓN ---
# Definimos la ruta base relativa a donde está este script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')

# Los GPIO que vamos a simular
GPIO_PINS = [17, 22, 27]

class GPUIOsimulador:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador GPIO Raspberry Pi")
        self.root.geometry("950x600")
        self.root.configure(bg="#f0f0f0")

        # Asegurar que existan las carpetas y archivos
        self.verificar_estructura()

        # Cargar imágenes (o usar colores si no existen)
        self.img_on = self.cargar_imagen("on.png")
        self.img_off = self.cargar_imagen("off.png")

        # Diccionario para guardar referencias a los widgets de cada PIN
        self.gpio_widgets = {}

        # Título Principal
        tk.Label(root, text="Panel de Control GPIO", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=15)

        # Contenedor de los pines
        frame_pines = tk.Frame(root, bg="#f0f0f0")
        frame_pines.pack(expand=True)

        #Contenedor de Temporizadores
        frame_timers = tk.Frame(root, bg = "#f0f0f0")
        frame_timers.pack(expand = True)

	#PROGRAMACIÓN CRON ---
        frame_cron = tk.LabelFrame(root, text="Programación Automática (CRON)", padx=10, pady=10)
        frame_cron.pack(pady=20)
        
	#BOTÓN: TIMER 
        btn_timer = tk.Button(frame_cron, 
                              text="TIMER (Rango)",
                              bg="#FFD700", fg="black",
                              command=self.temporizador)
        btn_timer.pack(side="left", padx=30)

        # Crear interfaz para cada PIN
        for pin in GPIO_PINS:
            self.crear_columna_gpio(frame_pines, pin)

        # --- EL CORAZÓN DEL SISTEMA ---
        # Iniciamos el ciclo de monitoreo automático
        self.monitor_cambios_externos()

    def verificar_estructura(self):
        """Crea la carpeta data y los archivos .txt si no existen"""
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
        
        for pin in GPIO_PINS:
            archivo = os.path.join(DATA_DIR, f"gpio{pin}.txt")
            if not os.path.exists(archivo):
                with open(archivo, "w") as f:
                    f.write("0") # Inicializar apagado

    def cargar_imagen(self, nombre_archivo):
        """Intenta cargar imagen, retorna None si falla para usar modo texto/color"""
        ruta = os.path.join(ASSETS_DIR, nombre_archivo)
        if os.path.exists(ruta):
            try:
                # Usamos PhotoImage nativo de Tkinter
                return tk.PhotoImage(file=ruta).subsample(4, 4) # subsample reduce tamaño si es muy grande
            except Exception as e:
                print(f"Error cargando imagen {nombre_archivo}: {e}")
                return None
        return None

    def crear_columna_gpio(self, padre, pin):
        """Crea los elementos visuales para un solo PIN"""
        frame = tk.Frame(padre, bg="white", bd=2, relief="groove", padx=15, pady=15)
        frame.pack(side="left", padx=10)

        # Etiqueta Título
        lbl_titulo = tk.Label(frame, text=f"GPIO {pin}", font=("Arial", 12, "bold"), bg="white")
        lbl_titulo.pack(pady=5)

        # Indicador Visual (Imagen o Cuadro de color)
        lbl_estado = tk.Label(frame, bg="white")
        lbl_estado.pack(pady=5)

        #=========================================================#
        #===================FRAMES INTERNOS ======================#

        #Frame para pares de Botones Bash

        frame_bash = tk.Frame(frame, bg="white")
        frame_bash.pack(pady=5)

        #Frame para pares de Botones en C
        frame_c = tk.Frame(frame, bg="white")
        frame_c.pack(pady=5)

        #Frame para pares de Botones en Assambler
        frame_asm = tk.Frame(frame, bg="white")
        frame_asm.pack(pady=5)

        # Botones de control manual con Bash
        btn_on = tk.Button(frame_bash, text="on bash", fg="white", bg="#3CB371", command = lambda p=pin: self.ejecutar_script_on(p))
        btn_on.pack(side="left", padx=5)

        btn_off = tk.Button(frame_bash, text="off bash", fg="white", bg="#CD5C5C", command =lambda p=pin: self.ejecutar_script_off(p))
        btn_off.pack(side="left", padx=0)

        # Botones de control manual con c
        btn_on = tk.Button(frame_c, text="on c", fg="white", bg="#3CB371", command = lambda p=pin: self.ejecutar_script_on_c(p))
        btn_on.pack(side="left", padx=5)

        btn_off = tk.Button(frame_c, text="off c", fg="white", bg="#CD5C5C", command =lambda p=pin: self.ejecutar_script_off_c(p))
        btn_off.pack(side="left", padx=0)

        # Botones de control manual con assembler
        btn_on = tk.Button(frame, text="on asm", fg="white", bg="#3CB371", command = lambda p=pin: self.ejecutar_script_on_asm(p))
        btn_on.pack(side="left", padx=5)

        btn_off = tk.Button(frame, text="off asm", fg="white", bg="#CD5C5C", command =lambda p=pin: self.ejecutar_script_off_asm(p))
        btn_off.pack(side="left", padx=5)

        # Guardamos referencias para actualizarlas luego
        self.gpio_widgets[pin] = {
            "label_img": lbl_estado,
            "estado_actual": None # Para saber si cambió y evitar parpadeo
        }

        #====================================================================#
        #=========================FUNCIONES==================================#

    #========================CRON=========================================#

    def save(self):

        #Validar PIN
        pin = self.pin_seleccionado.get()
        if not pin.isdigit():
            messagebox.showerror("Error de PIN", "Debe seleccionar un PIN GPIO válido.")
            return
            
        # Obtener valores y eliminar espacios
        mi_str = minini.get().strip()
        hi_str = horai.get().strip()
        hf_str = horaf.get().strip()
        mf_str = minf.get().strip()
        
        if not mi_str or not hi_str or not hf_str or not mf_str:
            messagebox.showerror("Error de Validación", "Todos los campos de tiempo son obligatorios.")
            return
        
        def validar_tiempo(valor_str, nombre_campo, rango_max):
            """Intenta convertir el valor a entero y valida su rango."""
            try:
                valor_int = int(valor_str)
                if 0 <= valor_int <= rango_max:
                    return valor_int
                else:
                    raise ValueError(f"Valor fuera de rango: {valor_int}")
            except ValueError:
                messagebox.showerror("Error de Formato", 
                                     f"'{nombre_campo}' debe ser un número entero entre 0 y {rango_max}.")
                return None

        mi = validar_tiempo(mi_str, "Minuto Inicial", 59)
        if mi is None: return
        mf = validar_tiempo(mf_str, "Minuto Final", 59)
        if mf is None: return

        hi = validar_tiempo(hi_str, "Hora Inicial", 23)
        if hi is None: return
        hf = validar_tiempo(hf_str, "Hora Final", 23)
        if hf is None: return

        dia = "*"
        mes = "*"
        ism = "*"
        tab = " "
        user = "root"
        
        mi_cron = str(mi)
        hi_cron = str(hi)
        mf_cron = str(mf)
        hf_cron = str(hf)
        
        path1 = f"/home/klopz7/proyecto_gpio/scripts/on{pin}.sh"
        path2 = f"/home/klopz7/proyecto_gpio/scripts/off{pin}.sh"

        cadena1 = (mi_cron + tab + hi_cron + tab + dia + tab + mes + tab + ism + tab + user + tab + path1)
        cadena2 = (mf_cron + tab + hf_cron + tab + dia + tab + mes + tab + ism + tab + user + tab + path2)

        os.system("sudo chmod -R 777 /etc/cron.d/evento1")
        os.system("sudo chmod -R 777 /etc/cron.d/evento2")

        pf1 = open("/etc/cron.d/evento1", "w")
        pf1.write(cadena1)
        pf1.write("\n")
        pf1.close()

        pf2 = open("/etc/cron.d/evento2", "w")
        pf2.write(cadena2)
        pf2.write("\n")
        pf2.close()

        time.sleep(0.1)
                
        os.system("sudo chmod -R 755 /etc/cron.d/evento1")
        os.system("sudo chmod -R 755 /etc/cron.d/evento2")
        time.sleep(0.1)
        os.system("sudo /etc/init.d/cron restart")
        
        messagebox.showinfo("Éxito", f"Programación CRON para GPIO {pin} guardada correctamente. Se reinició el servicio CRON.")

        #CERRAR VENTANA
        self.v1.destroy()
    
    def temporizador(self):
        
        global v1
        self.v1=Toplevel(self.root)
        self.v1.title("Temporizador")
        self.v1.geometry("330x290+300+200")
        self.v1.resizable(False, False)
        text2=font.Font(family="Helvetica",size=12)
        frame_content = tk.Frame(self.v1, padx=10, pady=10)
        frame_content.pack(fill="both", expand=True)
        
        label_horai=Label(frame_content,text="Hora Inicial:",font=text2).place(x=10,y=80)
        label_minini=Label(frame_content,text="Minuto Inicial:",font=text2).place(x=10,y=120)
        label_horaf=Label(frame_content,text="Hora Final:",font=text2).place(x=10,y=160)
        label_minf=Label(frame_content,text="Minuto Final :",font=text2).place(x=10,y=200)

        self.pin_seleccionado = StringVar(self.v1, value = str(GPIO_PINS[0]))  

        global horai,minini,horaf,minf
        horai=StringVar()
        minini=StringVar()
        horaf=StringVar()
        minf=StringVar()


        tk.Label(frame_content, text="GPIO a Programar: ", font = text2).pack(pady=5)

        opciones_pines = [str(p) for p in GPIO_PINS]

        option_menu_pin = tk.OptionMenu(frame_content, self.pin_seleccionado, *opciones_pines)
        option_menu_pin.pack(pady=2)
        
        txt_horai=Entry(frame_content,textvariable=horai,width=10).place(x=120,y=80)
        txt_minini=Entry(frame_content,textvariable=minini,width=10).place(x=120,y=120)
        txt_horaf=Entry(frame_content,textvariable=horaf,width=10).place(x=120,y=160)
        txt_minf=Entry(frame_content,textvariable=minf,width=10).place(x=120,y=200)
        btn_save=Button(frame_content,text="Programar",bg="cyan",command=self.save).place(x=200,y=240)

    #==========================================================================================#
    #=========================LECTURA Y ESCRITURA DE LOS ARCHIVOS GPIO=========================#  
    def leer_estado_archivo(self, pin):
        """Lee el archivo txt del pin correspondiente"""
        archivo = os.path.join(DATA_DIR, f"gpio{pin}.txt")
        try:
            with open(archivo, "r") as f:
                estado = f.read().strip()
                return estado # Retorna '1' o '0'
        except FileNotFoundError:
            return "0"
                  

    def escribir_estado_archivo(self, pin, nuevo_estado):
        """Escribe en el archivo txt"""
        archivo = os.path.join(DATA_DIR, f"gpio{pin}.txt")
        with open(archivo, "w") as f:
            f.write(nuevo_estado)
            
    #===========================================================================================#
    #=========================FUNCIONES DE LOS ARCHIVOS BASH/ C/ ASM==============================#

    def ejecutar_script_on(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/scripts/on{pin}.sh"
        os.system(f"sudo {script_path} &")


    def ejecutar_script_off(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/scripts/off{pin}.sh"
        os.system(f"sudo {script_path} &")

    def ejecutar_script_on_c(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/c_src/c_gpio{pin}_on"
        os.system(f"sudo {script_path} &")

    def ejecutar_script_off_c(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/c_src/c_gpio{pin}_off"
        os.system(f"sudo {script_path} &")

    def ejecutar_script_on_asm(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/asm_src/gpio{pin}_on"
        os.system(f"sudo {script_path} &")


    def ejecutar_script_off_asm(self, pin):
        script_path = f"/home/klopz7/proyecto_gpio/asm_src/gpio{pin}_off"
        os.system(f"sudo {script_path} &")

    #=========================================================================#
    #========================FUNCION CRON=====================================#
       
    def resetear_campos_cron(self):
        self.cron_minuto.set('*')
        self.cron_hora.set('*')
        
    #==================================================================================================#
    #==============================FUNCION DE REFRESCO DE PANTALLA=====================================#
   
    def monitor_cambios_externos(self):
        """
        Esta función se ejecuta cada 200ms.
        Lee los archivos y actualiza la interfaz si algo cambió.
        Esto permite detectar cambios hechos por Cron, C o Shell.
        """
        for pin in GPIO_PINS:
            estado_leido = self.leer_estado_archivo(pin)
            widgets = self.gpio_widgets[pin]

            # Solo actualizamos si el estado visual no coincide con el archivo
            if widgets["estado_actual"] != estado_leido:
                widgets["estado_actual"] = estado_leido
                
                # Lógica visual
                lbl = widgets["label_img"]
                
                if estado_leido == "1":
                    if self.img_on:
                        lbl.config(image=self.img_on, text="")
                    else:
                        lbl.config(image="", text="ON", bg="green", fg="white", width=5, height=2)
                else:
                    if self.img_off:
                        lbl.config(image=self.img_off, text="")
                    else:
                        lbl.config(image="", text="OFF", bg="red", fg="white", width=5, height=2)

        # Programar la próxima ejecución en 200 milisegundos
        self.root.after(200, self.monitor_cambios_externos)

# =====================================================================================================#
# ===================================PUNTO DE ENTRADA DE LA APP========================================#
if __name__ == "__main__":
    root = tk.Tk()
    app = GPUIOsimulador(root)
    root.mainloop()
