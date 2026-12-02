from databricks.connect import DatabricksSession

spark = DatabricksSession.builder.remote(cluster_id="1118-103541-aeshzq9o").getOrCreate()
spark.sql("SELECT 1").show()