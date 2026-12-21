import sys
from pathlib import Path

import qrcode

# 二维码参数
ERROR_CORRECTION = qrcode.constants.ERROR_CORRECT_M  # 纠错级别，L 7%，M 15%，Q 25%，H 30%
BORDER = 4  # 码边距

# 加密矩阵
def encrypt_matrix(matrix):
    # 先奇后偶排列矩阵的行和列
    matrix = matrix[::2] + matrix[1::2]

    for i, row in enumerate(matrix):
        matrix[i] = row[::2] + row[1::2]

    return matrix

# 解密矩阵
def decrypt_matrix(matrix):
    # 还原矩阵的列和行
    middle = (len(matrix) + 1) // 2

    for row in matrix:
        row[::2], row[1::2] = row[:middle], row[middle:]

    matrix[::2], matrix[1::2] = matrix[:middle], matrix[middle:]

    return matrix

# 将二维码矩阵转换为字符
def render_matrix(matrix):
    return "\n".join(
        "".join("██" if cell else "  " for cell in row)
        for row in matrix
    )

# 生成二维码
def generate_qr(encrypted):
    content = input("请输入二维码内容：")

    qr = qrcode.QRCode(
        error_correction=ERROR_CORRECTION,
        border=BORDER,
    )
    qr.add_data(content)
    qr.make(fit=True)

    matrix = qr.get_matrix()

    # 加密矩阵
    if encrypted:
        matrix = encrypt_matrix(matrix)

    # 终端输出字符二维码
    output = render_matrix(matrix)
    sys.stdout.write(output + "\n")

    # 保存 TXT 文件
    if input("是否保存为 TXT 文件？(y/n)：").strip().lower() == "y":

        # 保存二维码内容
        if not encrypted and input("是否在 TXT 中显示二维码内容？(y/n)：").strip().lower() == "y":
            output = (
                    content
                    + "\n"
                    + "=" * len(output.split("\n", 1)[0])
                    + "\n"
                    + output
            )

        Path("qrcode.txt").write_text(output, encoding="utf-8")
        print("已保存为 qrcode.txt")

# 解密二维码
def solve_qr():
    # 读取 TXT 文件
    source_path = Path(input("请输入 TXT 文件路径：").strip().strip('"'))

    # 读取二维码矩阵
    lines = source_path.read_text(encoding="utf-8").splitlines()

    matrix = [
        [line[i:i + 2] == "██" for i in range(0, len(line), 2)]
        for line in lines
    ]

    # 解密矩阵
    matrix = decrypt_matrix(matrix)

    # 终端输出字符二维码
    output = render_matrix(matrix)
    sys.stdout.write(output + "\n")

    # 生成解密 TXT 文件
    output_path = source_path.with_name(
        f"{source_path.stem}_decrypted{source_path.suffix}"
    )

    output_path.write_text(output, encoding="utf-8")
    print(f"已保存解密结果：{output_path}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    print("请选择操作：")
    print("1. 生成普通二维码")
    print("2. 生成加密二维码")
    print("3. 解密字符二维码")

    choice = input("请输入选项 (1/2/3)：").strip()

    if choice == "1":
        generate_qr(False)
    elif choice == "2":
        generate_qr(True)
    elif choice == "3":
        solve_qr()


if __name__ == "__main__":
    main()
