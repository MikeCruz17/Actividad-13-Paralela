# 🧠 Word Count con Apache Spark (RDD)

Este proyecto implementa un conteo de palabras utilizando Apache Spark con la API de RDD (Resilient Distributed Dataset). Está diseñado para ejecutarse localmente y demostrar el poder del procesamiento distribuido, incluso en entornos personales como Windows.

---

## 📁 Estructura del Proyecto

```
Actividad-13-Paralela/
├── data/
│   └── input.txt         # Archivo de entrada con texto
├── results/
│   └── rdd_output/       # Carpeta de salida (se genera automáticamente)
├── wordcount_rdd.py      # Código principal en Python
└── README.md             # Este archivo
```

---

## ⚙️ Requisitos

- **Python**: 3.10 (compatible con PySpark)
- **Java**: JDK 8 o superior (JAVA_HOME debe estar definido)
- **Apache Spark**: versión 3.3.0 o superior
- **Hadoop**: solo winutils.exe para compatibilidad en Windows
- **psutil**: (opcional, mejora el manejo de memoria)

Instalación de dependencias en Python:

```bash
pip install pyspark psutil
```

---

## ⚙️ Configuración en Windows

1. **JAVA_HOME**: Apunta a la carpeta de instalación de Java  
   Ejemplo: `C:\Program Files\Java\jdk-17`

2. **HADOOP_HOME**: Apunta a la carpeta donde se encuentre `winutils.exe`  
   Ejemplo: `C:\hadoop`

3. **Agregar a PATH**:
   - `%JAVA_HOME%\bin`
   - `%HADOOP_HOME%\bin`

4. Verifica que `winutils.exe` esté en:  
   `C:\hadoop\bin\winutils.exe`

---

## 🧪 Ejecución del Script

Antes de ejecutar el script, establece las variables de entorno de PySpark (en PowerShell):

```powershell
$env:PYSPARK_PYTHON="C:\Users\Usuario\AppData\Local\Programs\Python\Python310\python.exe"
$env:PYSPARK_DRIVER_PYTHON="C:\Users\Usuario\AppData\Local\Programs\Python\Python310\python.exe"
python wordcount_rdd.py
```

---

## 💡 ¿Cómo funciona el script?

El archivo `wordcount_rdd.py` realiza lo siguiente:

1. Carga un archivo de texto.
2. Divide las líneas en palabras.
3. Mapea cada palabra como clave y le asigna el valor 1.
4. Reduce por clave para contar ocurrencias.
5. Muestra el resultado y lo guarda como salida.

---

## ✅ Ejemplo de Entrada (`data/input.txt`)

```
hello world
hello spark
this is a test
```

---

## ✅ Ejemplo de Salida (`results/rdd_output/part-00000`)

```
('hello', 2)
('world', 1)
('spark', 1)
('this', 1)
('is', 1)
('a', 1)
('test', 1)
```

---

## 📚 Contribución

¡Pull requests y sugerencias son bienvenidas!

---

## 🧑‍💻 Autor

**Miguel Cruz** 24-0195 — Estudiante de Ingeniería en TIC
