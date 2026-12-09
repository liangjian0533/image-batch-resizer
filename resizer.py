"""图片批量缩放工具。

依赖: pip install Pillow
"""

import argparse
import os

from PIL import Image, ImageDraw


def main():
    parser = argparse.ArgumentParser(description="图片批量缩放工具")
    parser.add_argument("source", help="源目录")
    parser.add_argument("--out", default="resized", help="输出目录")
    parser.add_argument("--width", type=int, help="目标宽度")
    parser.add_argument("--height", type=int, help="目标高度")
    parser.add_argument("--watermark", default="", help="水印文字")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    exts = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
    for name in sorted(os.listdir(args.source)):
        if not name.lower().endswith(exts):
            continue
        path = os.path.join(args.source, name)
        with Image.open(path) as img:
            size = tuple(s for s in (args.width, args.height) if s)
            if size:
                img.thumbnail(size)
            if args.watermark:
                layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
                draw = ImageDraw.Draw(layer)
                draw.text((10, 10), args.watermark, fill=(255, 255, 255, 160))
                img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
            target = os.path.join(args.out, name)
            img.save(target)
            print(f"已处理: {name} -> {img.size}")


if __name__ == "__main__":
    main()
