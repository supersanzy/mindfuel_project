import yaml

def load_config(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content =  yaml.safe_load(file)

        if content is None:
            raise ValueError(f"YAML configuration file is empty: {file_path}")
        
        if not isinstance(content, dict):
            raise ValueError(f"Expected a YAML dictionary: {file_path}")
        
        return content
    
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML configuration: {file_path}") from e
    
    except FileNotFoundError as e:
        raise ValueError(f"File not found: {file_path}") from e


# content = load_config("/home/supersanzy/mindfuel_project/api_code/insert_users.yaml")
# rows = content.get("rows", [])
# # # print(content)
# # # print("------------------------")
# # # print(rows)
# if rows:
#     col_names = list(rows[0].keys())
# #     for row in rows:
# #         print(row)
# #     for col in col_names:
# #         print(col)
        
# values = [tuple(row.get(col) for col in col_names) for row in rows]
# print(values)