from pyspark import pipelines as dp
from pyspark.sql.functions import *
CATALOG = spark.conf.get("nwind.catalog")
STORAGE_PATH = spark.conf.get("nwind.storage_path")

# ============================================================
# CUSTOMERS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.customers"
)
def customers():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}customers/")

      return(df)

# ============================================================
# EMPLOYEES
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.employees"
)
def employees():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}employees/")

      return(df)

# ============================================================
# PRODUCTS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.products"
)
def products():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}products/")

      return(df)

# ============================================================
# CATEGORIES
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.categories"
)
def categories():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}categories/")

      return(df)

# ============================================================
# ORDERS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.orders"
)
def orders():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}orders/")

      return(df)

# ============================================================
# ORDER DETAILS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.order_details"
)
def order_details():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}orderdetails/")

      return (
        df
        .withColumnRenamed("Product Name", "product_name")
      )

# ============================================================
# SHIPPERS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.shippers"
)
def shippers():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}shippers/")

      return(df)

# ============================================================
# SUPPLIERS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.suppliers"
)
def suppliers():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}suppliers/")

      return(df)

# ============================================================
# SHIPMENTS
# ============================================================
@dp.table(
    name=f"{CATALOG}.bronze.shipments"
)
def shipments():

      df=spark.readStream.format("cloudFiles")\
            .option("cloudFiles.format","csv")\
            .option("header","true")\
            .option("cloudFiles.inferColumnTypes","true")\
            .option("quote",'"')\
            .option("escape",'"')\
            .option("multiLine","true")\
            .load(f"{STORAGE_PATH}shipments/")

      return(df)

