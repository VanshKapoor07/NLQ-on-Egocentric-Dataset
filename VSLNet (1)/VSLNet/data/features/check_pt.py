import torch

print("Hello, World!")

#python code to read .pt file from nlq_official_v1\official_EgoVLP\faf0c5ce-160e-4fc4-ac40-53d546bd3e29.pt, and print its content and shape



pt_file_path = r"nlq_official_v1\official_EgoVLP\0d8e0330-c51a-4963-8046-58adbede94bb.pt"
data = torch.load(pt_file_path)
print("Content:")
print(data)
print("Shape:")
print(data.shape)