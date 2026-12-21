
import sys
from pathlib import Path

import qrcode

# 二维码参数

ERROR_CORRECTION = qrcode.constants.ERROR_CORRECT_Q # 纠错级别，L 7%，M 15%，Q 25%，H 30%
BORDER = 4 # 码边距

# 确保终端使用 UTF-8
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 输入二维码内容
content = input("请输入二维码内容：")

# 生成二维码
qr = qrcode.QRCode(
    error_correction = ERROR_CORRECTION,
    border = BORDER,
)

qr.add_data(content)
qr.make(fit=True)

# 获取二维码矩阵
matrix = qr.get_matrix()

# ===== 二维码矩阵置乱 =====

# 按行置乱：奇数行在前，偶数行在后
matrix = matrix[::2] + matrix[1::2]

# 按列置乱：奇数列在前，偶数列在后
matrix = [
    row[::2] + row[1::2]
    for row in matrix
]

# ==========================

# 转换为字符
output = "\n".join(
    "".join("██" if cell else "  " for cell in row)
    for row in matrix
)

# 输出二维码
sys.stdout.write(output + "\n")

# 询问是否保存 TXT 文件
answer = input("是否保存为 TXT 文件？(y/n)：")

if answer.strip().lower() == "y":

    # 询问是否在 TXT 中显示二维码内容
    answer = input("是否在 TXT 中显示二维码内容？(y/n)：")

    if answer.strip().lower() == "y":
        # 计算包含左右码边距的二维码总宽度
        qr_width = len(matrix[0]) * 2

        # 添加内容和等号分隔线
        txt_output = (
                content
                + "\n"
                + "=" * qr_width
                + "\n"
                + output
        )
    else:
        txt_output = output

    Path("C:/Users/Pomfret/Downloads/qrcode.txt").write_text(
        txt_output,
        encoding="utf-8",
    )

    print("已保存为 qrcode.txt")
