from dune_client.client import DuneClient
import pandas as pd

dune = DuneClient("")
query_result = dune.get_latest_result()


# 获取查询结果中的数据行
query_rows = query_result.result.rows

# 提取需要的数据
data = []
for row in query_rows:
    data.append({
        'one_day_volume': row['one_day_volume'],
        'seven_day_volume': row['seven_day_volume'],
        'thirty_day_volume': row['thirty_day_volume'],
        'all_time_volume': row['all_time_volume']
    })

# 打印提取的数据
# for entry in data:
#     print(entry)

df = pd.DataFrame(data)

# 将 DataFrame 输出到 Excel 文件
df.to_excel('lq_volume.xlsx', index=False, engine='openpyxl')

print("数据已成功输出到 Excel 文件：lq_volume.xlsx")