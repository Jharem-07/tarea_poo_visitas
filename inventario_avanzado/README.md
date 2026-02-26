# 📦 Sistema Avanzado de Gestión de Inventario

## 📌 Descripción

Este proyecto consiste en el desarrollo de un sistema avanzado de gestión de inventarios para una tienda, aplicando los principios de la Programación Orientada a Objetos (POO).

El sistema permite administrar productos mediante un menú interactivo en consola e incluye almacenamiento persistente de datos utilizando archivos JSON, lo que permite conservar la información incluso después de cerrar el programa.

---

## 🎯 Objetivos del Proyecto

- Aplicar los conceptos de Programación Orientada a Objetos.
- Utilizar colecciones (diccionarios) para gestionar eficientemente los productos.
- Implementar lectura y escritura de archivos para almacenamiento persistente.
- Desarrollar un menú interactivo que permita realizar operaciones básicas sobre el inventario.

---

## 🏗️ Estructura del Proyecto

inventario_avanzado/  
│  
├── producto.py  
├── inventario.py  
├── main.py  
├── datos_inventario.json  
└── README.md  

Cada archivo cumple una función específica para mantener el código organizado y modular.

---

## 🧠 Aplicación de Programación Orientada a Objetos

### Clase Producto

La clase `Producto` representa cada elemento del inventario y contiene los siguientes atributos:

- ID (único)
- Nombre
- Cantidad
- Precio

Se aplicó encapsulamiento mediante atributos privados y métodos getters y setters.  
Además, se implementaron métodos para convertir los objetos en diccionarios, lo que facilita su almacenamiento en formato JSON.

---

### Clase Inventario

La clase `Inventario` administra todos los productos utilizando un diccionario, donde:

- La clave es el ID del producto.
- El valor es el objeto Producto.

El uso del diccionario permite búsquedas rápidas, actualización eficiente y mejor organización de los datos.

Se implementaron los siguientes métodos:

- Agregar producto
- Eliminar producto por ID
- Actualizar cantidad y precio
- Buscar productos por nombre
- Mostrar todos los productos
- Guardar en archivo
- Cargar desde archivo

---

## 💾 Persistencia de Datos

El sistema utiliza el módulo `json` de Python para almacenar el inventario en un archivo llamado `datos_inventario.json`.

Cuando el programa inicia, carga automáticamente los datos guardados.  
Cuando el usuario selecciona la opción de salir, el inventario se guarda automáticamente en el archivo.

Esto permite que la información no se pierda al cerrar el programa.

---

## 🖥️ Funcionalidades del Sistema

El menú interactivo permite realizar las siguientes acciones:

1. Agregar un producto  
2. Eliminar un producto  
3. Actualizar un producto  
4. Buscar producto por nombre  
5. Mostrar todos los productos  
6. Guardar y salir  

El sistema es sencillo, claro y fácil de utilizar.

---

## ⚙️ Cómo Ejecutar el Programa

1. Asegurarse de tener Python instalado.
2. Ejecutar el archivo `main.py` desde la terminal o entorno de desarrollo:

`python main.py`

El sistema cargará automáticamente los datos existentes si el archivo ya fue creado anteriormente.

---

## 📊 Decisiones de Diseño

- Se utilizó un diccionario para mejorar la eficiencia en la gestión de productos.
- Se separaron las clases en distintos archivos para mantener una estructura ordenada.
- Se aplicó encapsulamiento para proteger los atributos.
- Se implementó persistencia de datos mediante archivos JSON.

---

## 🚀 Conclusión

Este proyecto permitió aplicar conceptos avanzados de Python como:

- Programación Orientada a Objetos  
- Uso de colecciones  
- Manejo de archivos  
- Organización modular del código  

El sistema cumple con todos los requisitos solicitados y demuestra una correcta implementación de los fundamentos de programación avanzada.