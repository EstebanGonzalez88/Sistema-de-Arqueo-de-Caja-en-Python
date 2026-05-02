# Sistema de Arqueo de Caja en Python

## Descripción

Aplicación de escritorio desarrollada en Python con una interfaz gráfica moderna usando **CustomTkinter**. Permite realizar el arqueo de caja de forma rápida y eficiente, calculando el total de billetes y monedas contados y comparándolo con el total esperado para identificar diferencias.

## Características

✅ **Interfaz moderna**: Diseño limpio y profesional con CustomTkinter  
✅ **Cálculo automático**: Desglose de denominaciones (monedas y billetes)  
✅ **Comparación de totales**: Compara el total contado con el esperado  
✅ **Identificación de diferencias**: Indica si hay sobrante, faltante o si es correcto  
✅ **Botones de función**: Calcular y Limpiar campos  
✅ **Modo oscuro/claro**: Se adapta al sistema operativo  

## Denominaciones soportadas

- $0.50 (moneda)
- $1
- $2
- $5
- $10
- $20 (moneda)
- $20 (billete)
- $50
- $100
- $200
- $500
- $1,000

## Requisitos

- Python 3.8 o superior
- CustomTkinter

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/EstebanGonzalez88/Sistema-de-Arqueo-de-Caja-en-Python.git
cd Sistema-de-Arqueo-de-Caja-en-Python
```

2. Crear un entorno virtual (opcional pero recomendado):
```bash
python -m venv .venv
.venv\Scripts\activate  # En Windows
```

3. Instalar dependencias:
```bash
pip install customtkinter
```

## Uso

Ejecutar la aplicación:
```bash
python arqueo.py
```

### Pasos para usar:

1. Ingresa la cantidad de cada denominación (billetes y monedas)
2. Ingresa el total esperado según tus registros de ventas
3. Presiona el botón **"Calcular"** para ver el resultado
4. El sistema mostrará:
   - Desglose de cada denominación
   - Total contado
   - Total esperado
   - Diferencia (SOBRANTE, FALTANTE o CORRECTO)

5. Presiona **"Limpiar"** para reiniciar los campos

## Ejemplo de resultado

```
0.5 x 10 = $5.00
1 x 300 = $300.00
...

--------------------------
TOTAL CONTADO: $15,789.50
TOTAL ESPERADO: $15,800.00
DIFERENCIA: -$10.50 (FALTANTE)
```

## Tecnologías utilizadas

- **Python 3.x** - Lenguaje de programación
- **CustomTkinter** - Librería para interfaz gráfica moderna
- **Tkinter** - Librería base para interfaces gráficas

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Autor

**Esteban González**

## Contribuciones

Las contribuciones son bienvenidas. Para cambios significativos, abre un issue primero para discutir los cambios propuestos.

---

**Última actualización:** Mayo 2026
