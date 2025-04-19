from datetime import date
import os
from dotenv import load_dotenv
import snowflake.connector

import data_simulator
from trend_detection import detect_trend


load_dotenv()
TABLE_NAME = os.getenv("SNOWFLAKE_TABLE_NAME")

# Snowflake connection parameters
def get_connection():
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA"),
    )

# Function to fetch real values and predictions from Snowflake
def fetch_data():
    # conn = get_connection()
    # cursor = conn.cursor()

    # # Query to fetch real values and predictions 
    result= {}
    # # try:
    # query_real = f"""
    #     select "product_key", "transaction_date", "total_quantity" from ecommerce.public.sales_ml order by "transaction_date"
    # """
    # query_predicted = f"""
    #     select series, ts, forecast from ecommerce.public.my_forecasts_first order by ts
    # """
    # cursor.execute(query_real)
    # rows_real = cursor.fetchall()

    # cursor.execute(query_predicted)
    # rows_predicted = cursor.fetchall()


    # print("\n\n\nstape 0 : rows_real optained\n\n\n")

    # rows_real = [(str(product), date( *map(int, d.split('-'))), value) for product, d, value in rows_real]
    # rows_predicted = [(product, d.date(), int(value)) for product, d, value in rows_predicted]
    # print(rows_predicted)
    # # # Simulate data for testing purposes
    rows = data_simulator.simulate_data()

    # print(len(rows_real), " rows_real")
    # print(len(rows_predicted), " rows_predicted")

    # all_rows = rows_real + rows_predicted
    print("\n\n\nstape 1 : rows_real optained\n\n\n")

    # today = date(2024, 3, 30)

    # for product, d, value in rows_real:
    #     if product not in result:
    #         result[product] = {"real": {"date":[], "value":[]}, "predicted": {"date":[], "value":[]}}
        
    #     result[product]["real"]["date"].append(d)
    #     result[product]["real"]["value"].append(value)
    
    # for product, d, value in rows_predicted:
    #     if product not in result:
    #         result[product] = {"real": {"date":[], "value":[]}, "predicted": {"date":[], "value":[]}}        
    #     result[product]["predicted"]["date"].append(d)
    #     result[product]["predicted"]["value"].append(value)

    # # Separate real and predicted values
    today = date.today()
    for product, d, value in rows:
        # year, month, day = map(int, d.split('-'))
        # d = date(year, month, day)
        if product not in result:
            result[product] = {"real": {"date":[], "value":[]}, "predicted": {"date":[], "value":[]}}

        if d < today:
            result[product]["real"]["date"].append(d)
            result[product]["real"]["value"].append(value)
        else:
            result[product]["predicted"]["date"].append(d)
            result[product]["predicted"]["value"].append(value)
    
    
    for product in result:
        # # obtenir seulement les 30 valeurs
        result[product]["real"]["date"] = result[product]["real"]["date"][-30:]
        result[product]["real"]["value"] = result[product]["real"]["value"][-30:]
        result[product]["predicted"]["date"] = result[product]["predicted"]["date"][-30:]
        result[product]["predicted"]["value"] = result[product]["predicted"]["value"][-30:]
        result[product]["predicted"]["date"].insert(0, result[product]["real"]["date"][-1])
        result[product]["predicted"]["value"].insert(0, result[product]["real"]["value"][-1])
        result[product]["real_trend"] = detect_trend(result[product]["real"]["value"])
        result[product]["predicted_trend"] = int(-1*detect_trend(list(reversed(result[product]["predicted"]["value"][:4])))),

    print("\n\n\nstape 2 : result optained\n\n\n")
    return result
    # except Exception as e:
    #     print(f"\n\n\nError fetching data: {e}\n\n\n")
    #     return {}
    # finally:
    #     print("\n\n\nfinally : closing connection\n\n\n")
    #     cursor.close()
    #     conn.close()