## 将文件夹下面的翻译文件提取出来
import os
import shutil

# 设置源文件夹和目标文件夹路径
source_folder = r'I:\AiTranslatorV2.1.5\翻译数据'  # 替换为原始文件夹路径
destination_folder = r'D:\blgame_and_tool\game\弄り遊戯（リマスター版）\GameMaterial\itazura_dsm_decrypt_translate'  # 替换为目标文件夹路径

# # 确保目标文件夹存在
os.makedirs(destination_folder, exist_ok=True)

# 使用 os.walk 遍历源文件夹及其子文件夹
for root, dirs, files in os.walk(source_folder):
    for file in files:
        # 检查文件是否为.txt文件并且文件名包含数字
        if file.endswith('.txt') and any(char.isdigit() for char in file):
            print(file)
            # 构造完整的源文件路径和目标文件路径
            source_file = os.path.join(root, file)
            destination_file = os.path.join(destination_folder, file)
            
            # 复制文件到目标文件夹
            shutil.copy(source_file, destination_file)
            print(f"已复制文件: {source_file} 到 {destination_file}")
