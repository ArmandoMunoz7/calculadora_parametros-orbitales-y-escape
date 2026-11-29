Calculadora de parámetros orbitales y velocidad de escape


Herramienta CLI de Python enfocada en física orbital básica (periodo orbital y velocidad de escape), diseñada para calcular lo antes mencionado de un objeto orbitando a cierta altura un cuerpo celeste predefinido o personalizado en caso de no estar en la lista.

Funcionalidades:

Visualización de un menú con 4 cuerpos celestes (Tierra, Marte, Júpiter y Sol) con masa y radio propio de cada uno donde se ingresa la altura del objeto que se encuentra orbitándolo, y un extra para ingresar todos los datos en caso de no encontrarlo en dicho menú.

Validación de entradas numéricas mayores a 0, limpieza de pantalla y conversión de unidades.

Se implementan ecuaciones tales como la constante gravitacional, la masa y radio del cuerpo celeste van en unidades del SI (kg y m), el radio orbital suma radio + altura (desde el centro del cuerpo central hasta la altitud del objeto), y que el periodo orbital y la velocidad de escape se muestran también en minutos y km/h.

Se necesita versión de Python 3.10 o superior pro el uso de match / case.

Se aprendió a llevar fórmulas físicas a código, validar input con try/except, manejar bucles y notación científica y se pueden agregar más cuerpos celestes
