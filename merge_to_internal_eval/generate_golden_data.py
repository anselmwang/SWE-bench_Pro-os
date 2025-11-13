from datasets import load_dataset
import pandas as pd
import json
import os

os.makedirs('data_for_merge', exist_ok=True)

# 1. 生成 swe_bench_pro_full.csv
print("Loading SWE-bench Pro dataset...")
dataset = load_dataset('ScaleAI/SWE-bench_Pro', split='test')

# 转换为 DataFrame 并保存为 CSV
df = dataset.to_pandas()
df.to_csv('data_for_merge/swe_bench_pro_full.csv', index=False)
print(f"Generated swe_bench_pro_full.csv with {len(df)} instances")

# 2. 生成 gold_patches.json
patches = []
for item in dataset:
    if 'patch' in item:
        patches.append({
            "instance_id": item['instance_id'],
            "patch": item['patch'],
            "prefix": "gold"
        })

with open('data_for_merge/gold_patches.json', 'w') as f:
    json.dump(patches, f, indent=2)
print(f"Generated gold_patches.json with {len(patches)} patches")
