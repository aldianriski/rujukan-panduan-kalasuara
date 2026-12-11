#!/usr/bin/env python3
"""Validasi dan salin CSV publik Kalasuara ke paket dataset."""

import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

SOURCE = "https://kalasuara.com/assets/data/rujukan-panduan-kalasuara.csv"
DATA = Path(__file__).resolve().parent / "data/rujukan-panduan-kalasuara.csv"
FIELDS = ("bahasa", "panduan", "url_panduan", "label_rujukan", "url_rujukan", "domain")
MAX_BYTES = 1_000_000


def validate(data):
    if len(data) > MAX_BYTES:
        raise ValueError("Ukuran CSV melampaui batas pembaruan")
    reader = csv.DictReader(StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    if tuple(reader.fieldnames or ()) != FIELDS:
        raise ValueError("Skema CSV berubah")
    count = 0
    for row in reader:
        if None in row or not all(row.values()):
            raise ValueError(f"Kolom pada baris {reader.line_num} tidak lengkap")
        lang = row["bahasa"]
        guide = urlsplit(row["url_panduan"])
        ref = urlsplit(row["url_rujukan"])
        if (lang not in {"id", "en"} or guide.scheme != "https"
                or guide.netloc != "kalasuara.com" or guide.query or guide.fragment
                or not re.fullmatch(rf"/{lang}/panduan-[a-z0-9-]+/", guide.path)):
            raise ValueError(f"URL panduan pada baris {reader.line_num} tidak sah")
        if (ref.scheme != "https" or not ref.hostname or ref.hostname == "kalasuara.com"
                or ref.hostname != row["domain"] or ref.username or ref.password
                or ref.port not in (None, 443)):
            raise ValueError(f"URL rujukan pada baris {reader.line_num} tidak sah")
        if any(row[key].startswith(("=", "+", "-", "@", "\t", "\r")) for key in FIELDS):
            raise ValueError(f"Nilai spreadsheet pada baris {reader.line_num} harus berupa teks")
        count += 1
    if not count:
        raise ValueError("CSV tidak berisi rujukan")
    return count


def download():
    req = Request(SOURCE, headers={"User-Agent": "Kalasuara-Panduan-Dataset/1.0"})
    with urlopen(req, timeout=25) as reply:
        if reply.geturl() != SOURCE or reply.headers.get_content_type() != "text/csv":
            raise ValueError("Respons bukan CSV dari URL sumber")
        return reply.read(MAX_BYTES + 1)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Validasi CSV lokal.")
    args = cli.parse_args()
    data = DATA.read_bytes() if args.check else download()
    count = validate(data)
    if not args.check and (not DATA.exists() or DATA.read_bytes() != data):
        DATA.parent.mkdir(parents=True, exist_ok=True)
        DATA.write_bytes(data)
    print(f"{count} rujukan | SHA-256 {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
