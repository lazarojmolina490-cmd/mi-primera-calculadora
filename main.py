import tkinter as tk

# ---------- 1. COLORES ----------
AZUL = "#1565C0"
AZUL_OSCURO = "#0D47A1"
CELESTE = "#E3F2FD"
BLANCO = "#FFFFFF"

# ---------- 2. VENTANA ----------
ventana = tk.Tk()
ventana.title("Calculadora de Lázaro")
ventana.configure(bg=BLANCO)

ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()
ventana.geometry(f"{ancho}x{alto}")

# "u" es la medida que adapta todo al tamaño de la pantalla
u = min(ancho, alto // 2) / 100


def letra(tamano):
    # El número negativo significa que el tamaño va en píxeles
    return ("Arial", -max(1, int(tamano * u)), "bold")


# ---------- 3. LOGO Y TÍTULO ----------
d = int(20 * u)
logo = tk.Canvas(ventana, width=d, height=d, bg=BLANCO, highlightthickness=0)
logo.pack(pady=(int(3 * u), 0))
logo.create_oval(2, 2, d - 2, d - 2, fill=AZUL, outline=AZUL)
logo.create_text(d // 2, d // 2, text="LM", fill=BLANCO, font=letra(9))

tk.Label(ventana, text="Calculadora de Lázaro", bg=BLANCO,
         fg=AZUL_OSCURO, font=letra(6)).pack(pady=int(u))

# ---------- 4. PANTALLA DE RESULTADOS ----------
marco_pantalla = tk.Frame(ventana, bg=CELESTE)
marco_pantalla.pack(fill="x", padx=int(3 * u), pady=int(2 * u))

historial = tk.Label(marco_pantalla, text="", bg=CELESTE, fg=AZUL,
                     font=letra(5), anchor="e", width=1)
historial.pack(fill="x", padx=int(3 * u), pady=(int(u), 0))

pantalla = tk.Label(marco_pantalla, text="0", bg=CELESTE, fg=AZUL_OSCURO,
                    font=letra(13), anchor="e", width=1, height=1)
pantalla.pack(fill="x", padx=int(3 * u), pady=(0, int(2 * u)))

# ---------- 5. MEMORIA DE LA CALCULADORA ----------
actual = "0"       # número que se ve en pantalla
guardado = None    # primer número de la operación
operacion = None   # +, -, x o /
nuevo = False      # ¿el próximo dígito empieza un número nuevo?
error = False      # ¿se intentó dividir entre 0?


def mostrar(texto):
    largo = len(texto)
    if error:
        tamano = 6
    elif largo <= 11:
        tamano = 13
    else:
        tamano = 9
    pantalla.config(text=texto, font=letra(tamano))


def formato(numero):
    # Quita el ".0" y los decimales sobrantes
    return format(numero, ".12g")


# ---------- 6. FUNCIONES DE LOS BOTONES ----------
def borrar():
    global actual, guardado, operacion, nuevo, error
    actual = "0"
    guardado = None
    operacion = None
    nuevo = False
    error = False
    historial.config(text="")
    mostrar(actual)


def escribir(digito):
    global actual, nuevo
    if error:
        borrar()
    if nuevo:
        actual = "0"
        nuevo = False
        if operacion is None:
            historial.config(text="")
    if digito == ".":
        if "." not in actual:
            actual += "."
    elif actual == "0":
        actual = digito
    elif len(actual) < 15:
        actual += digito
    mostrar(actual)


def calcular():
    global actual, error
    segundo = float(actual)
    if operacion == "+":
        resultado = guardado + segundo
    elif operacion == "-":
        resultado = guardado - segundo
    elif operacion == "x":
        resultado = guardado * segundo
    else:
        if segundo == 0:
            error = True
            historial.config(text="Tocá C o un número")
            mostrar("No se puede dividir entre 0")
            return False
        resultado = guardado / segundo
    actual = formato(resultado)
    return True


def elegir_operacion(signo):
    global guardado, operacion, nuevo
    if error:
        return
    # Permite hacer cuentas seguidas, como 2 + 3 + 4
    if operacion is not None and not nuevo:
        if not calcular():
            return
    guardado = float(actual)
    operacion = signo
    nuevo = True
    historial.config(text=f"{formato(guardado)} {signo}")
    mostrar(actual)


def igual():
    global operacion, nuevo
    if error or operacion is None:
        return
    cuenta = f"{formato(guardado)} {operacion} {formato(float(actual))} ="
    if calcular():
        historial.config(text=cuenta)
        mostrar(actual)
        operacion = None
        nuevo = True


# ---------- 7. BOTONES ----------
teclado = tk.Frame(ventana, bg=BLANCO)
teclado.pack(fill="both", expand=True, padx=int(2 * u), pady=(0, int(4 * u)))

# (texto, fila, columna, cuántas columnas ocupa)
botones = [
    ("C", 0, 0, 3), ("/", 0, 3, 1),
    ("7", 1, 0, 1), ("8", 1, 1, 1), ("9", 1, 2, 1), ("x", 1, 3, 1),
    ("4", 2, 0, 1), ("5", 2, 1, 1), ("6", 2, 2, 1), ("-", 2, 3, 1),
    ("1", 3, 0, 1), ("2", 3, 1, 1), ("3", 3, 2, 1), ("+", 3, 3, 1),
    ("0", 4, 0, 1), (".", 4, 1, 1), ("=", 4, 2, 2),
]

for texto, fila, columna, ocupa in botones:
    if texto == "C":
        accion = borrar
        fondo, color = AZUL_OSCURO, BLANCO
    elif texto == "=":
        accion = igual
        fondo, color = AZUL_OSCURO, BLANCO
    elif texto in ("+", "-", "x", "/"):
        accion = lambda t=texto: elegir_operacion(t)
        fondo, color = AZUL, BLANCO
    else:
        accion = lambda t=texto: escribir(t)
        fondo, color = CELESTE, AZUL_OSCURO

    boton = tk.Button(teclado, text=texto, command=accion, bg=fondo, fg=color,
                      activebackground="#90CAF9", activeforeground=AZUL_OSCURO,
                      font=letra(9), bd=0, width=1, height=1)
    boton.grid(row=fila, column=columna, columnspan=ocupa, sticky="nsew",
               padx=int(u), pady=int(u))

# Hace que todos los botones se repartan el espacio por igual
for i in range(4):
    teclado.columnconfigure(i, weight=1, uniform="col")
for i in range(5):
    teclado.rowconfigure(i, weight=1, uniform="fila")

# ---------- 8. ARRANCAR ----------
ventana.mainloop()
