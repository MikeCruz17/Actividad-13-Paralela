from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, lower
import time

spark = SparkSession.builder.appName("WordCountDF").getOrCreate()

start_time = time.time()

# Cargar archivo como DataFrame
df = spark.read.text("data/input.txt")

# Procesamiento con DataFrame
words = (df.select(explode(split(lower(df.value), "\\s+")).alias("word"))
            .groupBy("word")
            .count()
            .orderBy("count", ascending=False))

# Guardar resultado
words.write.csv("results/df_output", header=True)

end_time = time.time()
print(f"DataFrame Duration: {end_time - start_time:.2f} seconds")
