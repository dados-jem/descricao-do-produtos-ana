"""Verifica o modelo de ficha ou calcula contraste a partir de cores medidas."""
import argparse
from collections import Counter, defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

PHOTO_SLOTS = {
    "text-banner__image": (1, 1, 1),
    "section__mini-banners": (3, 3, 2),
    "characteristics__image": (1, 4, 5),
    "section__mini-banners-text": (4, 4, 5),
}
REQUIRED_CLASSES = {
    "custom-description-lp": 1,
    "section__nav": 1,
    "section__text-banner": 1,
    "section__characteristics": 1,
    "description__line-text": 3,
    "section__book": 1,
    "section__only-text": 1,
    "section__autors": 1,
}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "param", "source", "track", "wbr"}


class Ficha(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ancestors = []
        self.classes = Counter()
        self.photos = defaultdict(list)

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        classes = set((attributes.get("class") or "").split())
        self.classes.update(classes)
        if tag == "img":
            for _, parent_classes in reversed(self.ancestors):
                slot = next(iter(parent_classes & PHOTO_SLOTS.keys()), None)
                if slot:
                    self.photos[slot].append(attributes)
                    break
        if tag not in VOID_TAGS:
            self.ancestors.append((tag, classes))

    def handle_endtag(self, tag):
        for index in range(len(self.ancestors) - 1, -1, -1):
            if self.ancestors[index][0] == tag:
                del self.ancestors[index:]
                break

    def handle_startendtag(self, tag, attributes):
        self.handle_starttag(tag, attributes)
        self.handle_endtag(tag)


def check_sheet(html):
    model = Ficha()
    model.feed(html)
    model.close()
    errors = []
    if re.search(r"{{[^{}]+}}", html):
        errors.append("Preencha os campos do modelo antes da publicação.")
    for name, count in REQUIRED_CLASSES.items():
        actual = model.classes[name]
        if actual != count:
            errors.append(f"{name} tem {actual} elementos de {count} esperados.")
    for slot, (count, width, height) in PHOTO_SLOTS.items():
        photos = model.photos[slot]
        if len(photos) != count:
            errors.append(f"{slot} tem {len(photos)} fotos de {count} esperadas.")
        for index, photo in enumerate(photos, 1):
            label = f"{slot}, foto {index}"
            source = urlsplit(photo.get("src") or "")
            if source.scheme != "https" or not source.netloc or source.username or source.password:
                errors.append(f"{label} precisa de uma URL HTTPS válida.")
            if not (photo.get("alt") or "").strip():
                errors.append(f"{label} precisa de texto alternativo.")
            dimensions = (photo.get("width") or "", photo.get("height") or "")
            if not all(re.fullmatch(r"[1-9][0-9]*", value) for value in dimensions):
                errors.append(f"{label} precisa de largura e altura.")
            elif int(dimensions[0]) * height != int(dimensions[1]) * width:
                errors.append(f"{label} deve declarar uma proporção de {width}:{height}.")
        if len(photos) > 1 and len({photo.get("src") for photo in photos}) != len(photos):
            errors.append(f"{slot} deve ter imagens diferentes.")
    return errors


def luminance(color):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("Use a cor calculada em hexadecimal, como #524a43.")
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [channel / 12.92 if channel <= 0.04045 else
              ((channel + 0.055) / 1.055) ** 2.4 for channel in channels]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    sheet = modes.add_parser("ficha", help="Confere o HTML preenchido do modelo.")
    sheet.add_argument("file", type=Path)
    contrast = modes.add_parser("contraste", help="Calcula a razão de contraste.")
    contrast.add_argument("text")
    contrast.add_argument("background")
    contrast.add_argument("--texto-grande", action="store_true")
    args = parser.parse_args()

    if args.mode == "ficha":
        try:
            errors = check_sheet(args.file.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        report = {"ok": not errors, "erros": errors}
    else:
        try:
            light, dark = sorted((luminance(args.text), luminance(args.background)), reverse=True)
        except ValueError as error:
            parser.error(str(error))
        ratio = (light + 0.05) / (dark + 0.05)
        minimum = 3 if args.texto_grande else 4.5
        report = {"ok": ratio >= minimum, "contraste": round(ratio, 4), "minimo": minimum}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
