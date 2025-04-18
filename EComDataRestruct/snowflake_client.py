from datetime import date
import os
# from dotenv import load_dotenv
# import snowflake.connector

import data_simulator
from trend_detection import detect_trend


# load_dotenv()
# TABLE_NAME = os.getenv("SNOWFLAKE_TABLE_NAME")

# # Snowflake connection parameters
# def get_connection():
#     return snowflake.connector.connect(
#         user=os.getenv("SNOWFLAKE_USER"),
#         password=os.getenv("SNOWFLAKE_PASSWORD"),
#         account=os.getenv("SNOWFLAKE_ACCOUNT"),
#         warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
#         database=os.getenv("SNOWFLAKE_DATABASE"),
#         schema=os.getenv("SNOWFLAKE_SCHEMA"),
#     )

# Function to fetch real values and predictions from Snowflake
def fetch_data():
    # conn = get_connection()
    # cursor = conn.cursor()

    # Query to fetch real values for the last 30 days and predictions for the next 30 days max
    result= {}
    try:
        # query = f"""
        #     SELECT PRODUCT, DATE, VALUE
        #     FROM {TABLE_NAME}
        #     WHERE DATE >= DATEADD(DAY, -30, CURRENT_DATE()) AND DATE <= DATEADD(DAY, 30, CURRENT_DATE())
        #     ORDER BY PRODUCT, DATE ASC
        # """
        # cursor.execute(query)
        # rows = cursor.fetchall()

        rows = data_simulator.simulate_data()

        print("\n\n\nstape 1 : rows optained\n\n\n")

        today = date.today()

        # Separate real and predicted values
        for product, d, value in rows:
            if product not in result:
                result[product] = {"real": {"date":[], "value":[]}, "predicted": {"date":[], "value":[]}}

            if d < today:
                result[product]["real"]["date"].append(d)
                result[product]["real"]["value"].append(value)
            else:
                result[product]["predicted"]["date"].append(d)
                result[product]["predicted"]["value"].append(value)
        
        
        for product in result:
            result[product]["predicted"]["date"].insert(0, result[product]["real"]["date"][-1])
            result[product]["predicted"]["value"].insert(0, result[product]["real"]["value"][-1])
            result[product]["real_trend"] = detect_trend(result[product]["real"]["value"])
            result[product]["predicted_trend"] = -1*detect_trend(list(reversed(result[product]["predicted"]["value"][:4]))),

        print("\n\n\nstape 2 : result optained\n\n\n")
        return result
    except Exception as e:
        print(f"\n\n\nError fetching data: {e}\n\n\n")
        return {}
    finally:
        print("\n\n\nfinally : closing connection\n\n\n")
        # cursor.close()
        # conn.close()