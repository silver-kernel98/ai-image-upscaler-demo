import argparse
from pathlib import Path
from PIL import Image

SUPPORTED = {'.jpg', '.jpeg', '.png', '.webp', '.bmp'}


def upscale_image(input_path: Path, output_path: Path, scale: int = 2) -> Path:
    # Local Lanczos upscaling, no cloud upload.
    if scale < 1 or scale > 4:
        raise ValueError('scale must be between 1 and 4')
    if input_path.suffix.lower() not in SUPPORTED:
        raise ValueError(f'Unsupported input format: {input_path.suffix}')

    with Image.open(input_path) as img:
        img = img.convert('RGB')
        new_size = (img.width * scale, img.height * scale)
        upscaled = img.resize(new_size, Image.Resampling.LANCZOS)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        upscaled.save(output_path, quality=95)
    return output_path


def parse_args():
    parser = argparse.ArgumentParser(description='Local offline image upscaler demo')
    parser.add_argument('input', type=Path, help='Input image path')
    parser.add_argument('-o', '--output', type=Path, default=None, help='Output image path')
    parser.add_argument('-s', '--scale', type=int, default=2, choices=range(1, 5), help='Upscale factor (1-4)')
    return parser.parse_args()


def main():
    args = parse_args()
    output = args.output
    if output is None:
        output = args.input.with_name(f'{args.input.stem}_x{args.scale}{args.input.suffix}')
    try:
        result = upscale_image(args.input, output, args.scale)
        print(f'Saved: {result}')
    except Exception as exc:
        print(f'Error: {exc}')
        raise SystemExit(1)


if __name__ == '__main__':
    main()
