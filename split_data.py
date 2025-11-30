import pandas as pd
import os



data_raw_path = './Data/BerkshireHathaway.csv'

data_raw_df = pd.read_csv(data_raw_path)

#tỉ lệ chia tập data 70% train - 30% test
split_index = int(len(data_raw_df)*0.7)

train_df = data_raw_df.iloc[:split_index].copy()               #70% data đầu dữ liệu
test_df = data_raw_df.iloc[split_index:].copy()                #30% data dữ liệu cuối cùng

# Lưu file CSV
train_df.to_csv("./Data/train.csv", index=False)
test_df.to_csv("./Data/test.csv", index=False)

print("Success:")
print("Train:", train_df.shape)
print("Test:", test_df.shape)