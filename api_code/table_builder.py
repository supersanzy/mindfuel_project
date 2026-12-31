import os
from dotenv import load_dotenv
from config_loader import load_config
import psycopg2
from psycopg2 import sql
from sqlalchemy import create_engine

load_dotenv()

create_table_config = load_config("/home/supersanzy/mindfuel_project/api_code/create_users.yaml")
insert_values_config = load_config("/home/supersanzy/mindfuel_project/api_code/insert_users.yaml")

database = create_table_config["database"]
schema = create_table_config["schema"]
table = create_table_config["table"]
rows = insert_values_config.get("rows", [])



conn = psycopg2.connect(
    dbname = os.getenv("DBNAME"),
    user = os.getenv("PGUSER"),
    password = os.getenv("PGPASSWORD"),
    host = os.getenv("PGHOST"),
    port = os.getenv("PGPORT")
)

column_defs = [
    sql.SQL("{} {}").format(sql.Identifier(col_name), sql.SQL(col_type))
    for col_name, col_type in table["columns"].items()
]

drop_query = sql.SQL("DROP TABLE IF EXISTS {};").format(
    sql.Identifier(schema, table["table_name"])
)

create_query = sql.SQL("CREATE TABLE IF NOT EXISTS {} ({})").format(
    sql.Identifier(schema, table["table_name"]),
    sql.SQL(", ").join(column_defs),
)


try:
    with conn:
        
        print(f"Successfully connected to the database: {database}")
        print("--------------------")
        print(f"Creating Table: {table}")
        print("--------------------")
        with conn.cursor() as cur:
            cur.execute(drop_query)
            cur.execute(create_query)
            print(f"{table} table created successfully")
            if rows:
                col_names = list(rows[0].keys())
                print("--------------------")
                print("Inserting records commencing...")
                print("--------------------")
                insert_query = sql.SQL("INSERT INTO {} ({}) VALUES ({});").format(
                    sql.Identifier(schema, table["table_name"]),
                    sql.SQL(", ").join(sql.Identifier(col) for col in col_names),
                    sql.SQL(", ").join(sql.Placeholder() for _ in col_names),
                )
                values = [tuple(row.get(col) for col in col_names) for row in rows]
                cur.executemany(insert_query, values)
                print("--------------------")
                print("inserting records done...")
                print("--------------------")

except ConnectionError as e:
    raise ValueError("Connection error") from e
finally:
    conn.close()

    
    