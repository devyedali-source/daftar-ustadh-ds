"""يقصّ رسمًا من صفحة كتاب كما يقصّه التطبيق، لرؤيته والتحقق منه.

python3 tools/figcrop.py books/MATS_1AS.pdf 34 0.1,0.2,0.9,0.6 /path/out.png
python3 tools/figcrop.py books/MATS_1AS.pdf 34 page /path/out.png     # الصفحة كاملة (لاختيار rect)

rect = (يسار، أعلى، يمين، أسفل) كنسب من عرض الصفحة وطولها. الصفحة تبدأ من 1.
"""
import os, sys, subprocess, tempfile, glob
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pdf_path(asset):
    hits = glob.glob(os.path.join(ROOT, "bookpacks", "*", "src", "main", "assets", asset))
    if not hits:
        sys.exit(f"الكتاب غير موجود: {asset}")
    return hits[0]


def main():
    asset, page, rect, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "110", "-png", pdf_path(asset), d + "/p"], check=True)
        img = Image.open(glob.glob(d + "/p*.png")[0])
        if rect != "page":
            l, t, r, b = map(float, rect.split(","))
            w, h = img.size
            img = img.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
        else:
            # شبكة خفيفة كل 10% لمساعدة اختيار rect
            from PIL import ImageDraw
            dr = ImageDraw.Draw(img)
            w, h = img.size
            for i in range(1, 10):
                dr.line([(w * i / 10, 0), (w * i / 10, h)], fill=(255, 0, 0), width=1)
                dr.line([(0, h * i / 10), (w, h * i / 10)], fill=(255, 0, 0), width=1)
        img.save(out)
    print(out, img.size)


if __name__ == "__main__":
    main()
