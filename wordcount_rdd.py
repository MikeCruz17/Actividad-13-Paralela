import os
import shutil
from pyspark import SparkConf, SparkContext

# 🚫 Borrar carpeta de salida si ya existe (Spark no sobreescribe)
output_path = "results/rdd_output"
if os.path.exists(output_path):
    shutil.rmtree(output_path)

# ✅ Configuración de Spark
conf = SparkConf().setAppName("WordCountRDD").setMaster("local[*]")
sc = SparkContext(conf=conf)

# ✅ Leer archivo
input_path = "data/input.txt"
lines = sc.textFile(input_path)

# 🧪 DEPURACIÓN 1: Verificar que se leyó contenido
print("=== DEBUG: Número de líneas ===")
print(lines.count())  # Cuántas líneas encontró

print("=== DEBUG: Primeras líneas ===")
print(lines.take(5))  # Las primeras 5 líneas

# ✅ Procesamiento: contar palabras
word_counts = (
    lines.flatMap(lambda line: line.split())  # Divide líneas en palabras
         .map(lambda word: (word, 1))         # Asigna valor 1 a cada palabra
         .reduceByKey(lambda a, b: a + b)     # Suma ocurrencias
)

# 🧪 DEPURACIÓN 2: Ver resultado antes de guardar
print("=== DEBUG: Conteo de palabras ===")
for word, count in word_counts.collect():
    print(f"{word}: {count}")

# ✅ Guardar resultado
word_counts.coalesce(1).saveAsTextFile(output_path)

# ✅ Finalizar Spark
sc.stop()
