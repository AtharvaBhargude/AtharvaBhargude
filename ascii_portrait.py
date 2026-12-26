#!/usr/bin/env python3
"""Generate a looping, neon ASCII portrait GIF from profile.jpg."""

import argparse
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parent
ASCII_RAMP = " .:-=+*#%@"
CHAR_COLUMNS = 78
FONT_SIZE = 12
FRAME_COUNT = 10
FRAME_DURATION_MS = 110
BACKGROUND = (5, 13, 18)


def load_font() -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for font_path in (
        Path(r"C:\Windows\Fonts\consola.ttf"),
        Path(r"C:\Windows\Fonts\lucon.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
        Path("/usr/share/fonts/truetype/liberation2/LiberationMono-Regular.ttf"),
    ):
        if font_path.is_file():
            return ImageFont.truetype(str(font_path), FONT_SIZE)
    return ImageFont.load_default()


def make_frames(photo: Image.Image) -> list[Image.Image]:
    font = load_font()
    cell_width = max(1, round(font.getlength("M")))
    line_height = max(1, FONT_SIZE + 3)
    rows = max(
        1,
        round(
            CHAR_COLUMNS
            * photo.height
            / photo.width
            * cell_width
            / line_height
        ),
    )
    luminance = ImageOps.autocontrast(
        photo.convert("L").resize(
            (CHAR_COLUMNS, rows),
            Image.Resampling.LANCZOS,
        ),
        cutoff=1,
    )
    pixels = luminance.tobytes()
    width = CHAR_COLUMNS * cell_width
    height = rows * line_height
    frames = []

    for frame_index in range(FRAME_COUNT):
        rng = random.Random(frame_index)
        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        glow_draw = ImageDraw.Draw(glow)
        foreground = Image.new("RGB", (width, height), BACKGROUND)
        foreground_draw = ImageDraw.Draw(foreground)

        for index, brightness in enumerate(pixels):
            x_index = index % CHAR_COLUMNS
            y_index = index // CHAR_COLUMNS
            ramp_index = round(brightness * (len(ASCII_RAMP) - 1) / 255)
            if rng.random() < 0.18:
                ramp_index = max(
                    0,
                    min(
                        len(ASCII_RAMP) - 1,
                        ramp_index + rng.choice((-1, 1)),
                    ),
                )
            character = ASCII_RAMP[ramp_index]
            if character == " ":
                continue

            intensity = 0.42 + brightness / 255 * 0.58
            cyan_mix = brightness / 255
            color = (
                round((0 * (1 - cyan_mix) + 60 * cyan_mix) * intensity),
                round((255 * (1 - cyan_mix) + 225 * cyan_mix) * intensity),
                round((125 * (1 - cyan_mix) + 255 * cyan_mix) * intensity),
            )
            position = (x_index * cell_width, y_index * line_height)
            foreground_draw.text(position, character, font=font, fill=color)
            glow_draw.text(
                position,
                character,
                font=font,
                fill=(*color, 100),
            )

        soft_glow = glow.filter(ImageFilter.GaussianBlur(radius=4))
        frame = Image.alpha_composite(
            foreground.convert("RGBA"),
            soft_glow,
        ).convert("RGB")
        frames.append(frame)

    return frames


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=ROOT / "atharva.jpeg",
        help="source photo (default: atharva.jpeg beside this script)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "assets" / "ascii_profile.gif",
        help="destination GIF (default: assets/ascii_profile.gif)",
    )
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(
            f"Photo not found: {args.input}. Place your own image at "
            f"{ROOT / 'atharva.jpeg'} or pass its path with --input."
        )

    with Image.open(args.input) as image:
        photo = ImageOps.exif_transpose(image).convert("RGB")

    frames = make_frames(photo)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        args.output,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"Created {args.output} ({len(frames)} frames, looping forever).")


if __name__ == "__main__":
    main()
