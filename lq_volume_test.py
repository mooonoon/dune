import pandas as pd
from dune_client.types import QueryParameter
from dune_client.client import DuneClient
from dune_client.query import QueryBase

# 读取 Excel 文件
input_file = r""   # 你的 Excel 文件名
sheet_name = 0              # 如果是第一个表，保持 0，或者改成表名
column_name = "address"      # 需要读取的列名
output_file = "lp_volume.xlsx" # 输出结果文件名

# 从 Excel 中读取需要查询的那一列
df_input = pd.read_excel(input_file, sheet_name=sheet_name)
values_to_query = df_input[column_name].dropna().tolist()

# 初始化 Dune 客户端（从环境变量读取 API Key，或直接传字符串）
# dune = DuneClient.from_env()
dune = DuneClient("")
# dune = DuneClient("你的API_KEY")  # 如果不用环境变量，可以直接写

# 保存查询结果
all_results = []

# 遍历每个值进行查询
for value in values_to_query:
    print(f"正在查询: {value}")
    query = QueryBase(
        query_id=,  # 你的 Dune Query ID
        params=[
            QueryParameter.text_type(name="Contract Address", value=str(value)),
        ],
    )

    try:
        result = dune.run_query(query)
        rows = result.result.rows
        for row in rows:
            all_results.append(row)
    except Exception as e:
        print(f"查询 {value} 失败: {e}")

# 将结果保存到 Excel
if all_results:
    df_output = pd.DataFrame(all_results)
    df_output.to_excel(output_file, index=False, engine="openpyxl")
    print(f"查询结果已保存到 {output_file}")
else:
    print("没有查询到任何结果。")
