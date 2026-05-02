import customtkinter as ctk
from tkinter import messagebox

# =========================
# CONFIGURACIÓN
# =========================

denominaciones = {
    "0.5": 0.5,
    "1": 1,
    "2": 2,
    "5": 5,
    "10": 10,
    "20m": 20,   # moneda
    "20": 20,    # billete
    "50": 50,
    "100": 100,
    "200": 200,
    "500": 500,
    "1000": 1000
}

# =========================
# FUNCIONES
# =========================

def calcular_total():
    total = 0
    resultado = ""

    try:
        esperado = float(esperado_entry.get() or 0)

        for key, value in entradas.items():
            cantidad = int(value.get() or 0)
            subtotal = cantidad * denominaciones[key]
            total += subtotal

            if cantidad > 0:
                resultado += f"{denominaciones[key]} x {cantidad} = ${subtotal:.2f}\n"

        resultado += "\n--------------------------\n"
        resultado += f"TOTAL CONTADO: ${total:.2f}\n"
        resultado += f"TOTAL ESPERADO: ${esperado:.2f}\n"
        diferencia = total - esperado
        resultado += f"DIFERENCIA: ${diferencia:.2f}"
        if diferencia > 0:
            resultado += " (SOBRANTE)"
        elif diferencia < 0:
            resultado += " (FALTANTE)"
        else:
            resultado += " (CORRECTO)"

        resultado_text.delete("0.0", "end")
        resultado_text.insert("0.0", resultado)

    except ValueError:
        messagebox.showerror("Error", "Ingresa solo números enteros para cantidades y decimal para total esperado")


def limpiar():
    for entry in entradas.values():
        entry.delete(0, "end")

    esperado_entry.delete(0, "end")
    resultado_text.delete("0.0", "end")


# =========================
# INTERFAZ
# =========================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

ventana = ctk.CTk()
ventana.title("Arqueo de Caja")
ventana.geometry("520x720")

titulo = ctk.CTkLabel(ventana, text="ARQUEO DE CAJA", font=("Arial", 16, "bold"))
titulo.pack(pady=10)

frame = ctk.CTkFrame(ventana)
frame.pack()

entradas = {}

# Crear inputs dinámicamente
for i, key in enumerate(denominaciones):
    label = ctk.CTkLabel(frame, text=f"${denominaciones[key]}:")
    label.grid(row=i, column=0, padx=10, pady=5)

    entry = ctk.CTkEntry(frame)
    entry.grid(row=i, column=1)

    entradas[key] = entry

# Total esperado
esperado_label = ctk.CTkLabel(ventana, text="Total esperado:")
esperado_label.pack(pady=5)

esperado_entry = ctk.CTkEntry(ventana)
esperado_entry.pack(pady=5)


# Botones
btn_frame = ctk.CTkFrame(ventana)
btn_frame.pack(pady=10)

calcular_btn = ctk.CTkButton(btn_frame, text="Calcular", command=calcular_total)
calcular_btn.grid(row=0, column=0, padx=10)

limpiar_btn = ctk.CTkButton(btn_frame, text="Limpiar", command=limpiar)
limpiar_btn.grid(row=0, column=1, padx=10)

# Resultado
resultado_text = ctk.CTkTextbox(ventana, height=18, width=60)
resultado_text.pack(pady=10, padx=20, fill="both", expand=True)

ventana.mainloop()