# image-batch-resizer

图片批量缩放工具。按目标尺寸等比缩放目录中的图片，并可叠加文字水印。

## 安装

```bash
pip install Pillow
```

## 用法

```bash
# 将图片等比缩放至不超过 800×600
python resizer.py ./photos --width 800 --height 600

# 添加水印
python resizer.py ./photos --width 800 --watermark "sample"
```

支持 jpg、jpeg、png、bmp、webp 格式；输出统一写入 `--out` 指定的目录。
