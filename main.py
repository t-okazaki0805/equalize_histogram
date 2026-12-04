# =====================================
# 標準ライブラリのインポート
# =====================================
import os
import argparse

# =====================================
# サードパーティライブラリのインポート
# =====================================
import cv2

# =====================================
# 画像保存用関数
# =====================================
def save_image(output_path, image):
    """画像を指定されたパスに保存する"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, image)

# =====================================
# ヒストグラム平坦化処理関数
# =====================================
def equalize_hsv_brightness(image):
    """HSVカラースペースの明度(V)チャンネルのみヒストグラム平坦化を適用"""
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    equalized_v = cv2.equalizeHist(v)
    hsv_merged = cv2.merge((h, s, equalized_v))
    result = cv2.cvtColor(hsv_merged, cv2.COLOR_HSV2BGR)
    return result

def equalize_grayscale(image):
    """画像をグレースケール変換してヒストグラム平坦化を適用"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized_gray = cv2.equalizeHist(gray)
    result = cv2.cvtColor(equalized_gray, cv2.COLOR_GRAY2BGR)
    return result

# =====================================
# 出力パス生成用関数
# =====================================
def build_output_path(output_dir, basename, suffix):
    """出力ファイルパスを組み立てる"""
    return os.path.join(output_dir, f"{basename}_{suffix}.png")

# =====================================
# メイン画像処理関数
# =====================================
def process_image(image_path, output_dir):
    """画像を読み込み、平坦化処理を適用して結果を保存"""
    image = cv2.imread(image_path)
    if image is None:
        print(f"エラー: 画像ファイル '{image_path}' を読み込めませんでした。")
        return False
    basename = os.path.splitext(os.path.basename(image_path))[0]
    # HSV明度のヒストグラム平坦化
    hsv_result = equalize_hsv_brightness(image)
    save_image(build_output_path(output_dir, basename, "hsv"), hsv_result)

    # グレースケールのヒストグラム平坦化
    gray_result = equalize_grayscale(image)
    save_image(build_output_path(output_dir, basename, "gray"), gray_result)

# =====================================
# エントリーポイント
# =====================================
def main():
    parser = argparse.ArgumentParser(description='画像のヒストグラム平坦化処理')
    parser.add_argument('input', help='入力画像ファイルのパス')
    parser.add_argument('-o', '--output', default="output", help='出力先ディレクトリ（デフォルト: output）')
    args = parser.parse_args()

    process_image(args.input, args.output)

if __name__ == "__main__":
    main()