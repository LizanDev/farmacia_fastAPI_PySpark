from pyspark.sql import SparkSession
from pyspark.sql import functions as F

def get_spark():
    return SparkSession.builder \
        .appName("PharmaAPI") \
        .master("local[*]") \
        .getOrCreate()

def resumen_por_categoria() -> list[dict]:
    spark = get_spark()
    df = spark.read.csv("data/dispensaciones.csv", header=True, inferSchema=True)

    resultado = df.groupBy("categoria") \
        .agg(
            F.sum("unidades_dispensadas").alias("total_dispensado"),
            F.countDistinct("principio_activo").alias("num_medicamentos")
        ) \
        .orderBy("total_dispensado", ascending=False)
    
    return resultado.toPandas().to_dict(orient="records")

def alertas_stock_critico() -> list[dict]:
    spark = get_spark()
    df = spark.read.csv("data/dispensaciones.csv", header=True, inferSchema=True)

    resultado = df.filter(F.col("stock_actual") <= F.col("stock_minimo")) \
        .select("farmacia", "principio_activo", "categoria", "stock_actual", "stock_minimo") \
        .withColumn("deficit", F.col("stock_minimo") - F.col("stock_actual")) \
        .orderBy("deficit", ascending=False)
    
    return resultado.toPandas().to_dict(orient="records")

def rendimiento_por_farmacia() -> list[dict]:
    spark = get_spark()
    df = spark.read.csv("data/dispensaciones.csv", header=True, inferSchema=True)

    resultado = df.groupBy("farmacia_id", "farmacia") \
        .agg(
            F.sum("unidades_dispensadas").alias("total_dispensado"),
            F.countDistinct("principio_activo").alias("variedad_medicamentos"),
            F.avg("unidades_dispensadas").alias("media_diaria")
        ) \
        .withColumn("media_diaria", F.round(F.col("media_diaria"), 2)) \
        .orderBy("total_dispensado", ascending=False)
    
    return resultado.toPandas().to_dict(orient="records")
        
