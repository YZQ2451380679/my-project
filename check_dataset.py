# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import pandas as pd

# 读取测试集
df = pd.read_parquet('.cache/cmrc2018_data/test.parquet')
print('数据集样例（前5条）：')
for i, row in df.head().iterrows():
    print(f"\n问题{i+1}: {row['question']}")
    print(f"上下文: {row['context'][:80]}...")
