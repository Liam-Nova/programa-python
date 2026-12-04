# 📦 Control de Inventario y Reabastecimiento - Fase 5 UNAD

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![UNAD](https://img.shields.io/badge/UNAD-ECBTI-005883)
![Estado](https://img.shields.io/badge/Estado-Finalizado-2ea44f)

Este repositorio contiene la solución algorítmica desarrollada en Python para el **Problema 3: Control de Inventario y Reabastecimiento**, correspondiente a la **Fase 5 - Evaluación Final POA** del curso **Fundamentos de Programación** de la Universidad Nacional Abierta y a Distancia (UNAD).

---

## 👨‍🎓 Información Académica
* **Estudiante:** Julián Andrés Del Campo Quevedo
* **Documento de Identificación:** Oculto por privacidad / Políticas UNAD
* **Grupo Colaborativo:** 213022_562
* **Programa Académico:** Ingeniería de Sistemas
* **Curso:** Fundamentos de Programación (Código: 213022)
* **Centro (CEAD):** CEAD Palmira
* **Tutor de Curso:** JOSE GERLI LARA ANAYA
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Escuela:** Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)

---

## 🎯 Descripción del Problema
El programa gestiona una matriz de datos que almacena información de al menos 5 artículos (6 artículos configurados en la solución) con la siguiente estructura por fila:

`[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]`

### **Regla de Negocio e Identificación de Condiciones**
El algoritmo evalúa mediante la función modular `calcular_cantidad_a_pedir` la cantidad exacta de unidades a solicitar por cada artículo:
* **Si `Stock actual < Stock mínimo requerido`:** La cantidad a pedir es la diferencia `(Stock mínimo - Stock actual)`.
* **Si `Stock actual >= Stock mínimo requerido`:** La cantidad a pedir es `0`.

Al finalizar, el programa genera un reporte en consola indicando el nombre de cada artículo y su correspondiente cantidad a reabastecer, junto con el total de artículos que requieren pedido y el total consolidado de unidades a solicitar.

---

## 📋 Tabla de Requerimientos

| Requerimiento | Descripción | Entradas | Salidas |
| :---: | :--- | :--- | :--- |
| **R1** | **Carga de Inventario:** Almacenar en una matriz la información de al menos 5 artículos. | Datos en matriz `[Código, Nombre, Stock actual, Stock mínimo]`. | Matriz cargada en memoria. |
| **R2** | **Cálculo de Reabastecimiento:** Evaluar condicionalmente si el stock actual está por debajo del mínimo requerido. | `Stock actual` (entero), `Stock mínimo` (entero). | Cantidad exacta a pedir por artículo. |
| **R3** | **Reporte Consolidado:** Imprimir en consola la lista con los artículos y sus cantidades a solicitar. | Datos procesados de la matriz. | Listado formateado en consola y totales de unidades a pedir. |

---

## ▶️ Ejecución

```bash
python solucion_problema3.py
```

---

## 📁 Estructura del Repositorio

```text
.
├── solucion_problema3.py   # Código fuente principal en Python con autoría propia
├── README.md               # Documentación detallada del proyecto
└── .gitignore              # Archivo para omitir archivos temporales de Git
```
