# -*- coding: utf-8 -*-
r"""
Yerel SQLite FTS5 Arama Aracı — İkinci Beyin
- Harici paket gerektirmez (Python standart kütüphanesi: sqlite3).
- İndeks dosyası gizli .beyin-index/index.db klasöründe tutulur (.gitignore ile Git dışı, Obsidian görmezden gelir).
- Kullanım:
    python scripts/beyin-ara.py sync
    python scripts/beyin-ara.py ara "ornek proje" --limit 8 --chars 280
    python scripts/beyin-ara.py durum
"""

import argparse
import os
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

# Windows terminalinde Türkçe karakterlerin düzgün görünmesi için UTF-8 ayarı
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Vault kökü (bu scriptin bulunduğu scripts/ klasörünün bir üstü)
VAULT_ROOT = Path(__file__).resolve().parent.parent

# İndeks dosyasının yerel konumu (gizli klasör, .gitignore ile hariç)
INDEX_DIR = VAULT_ROOT / ".beyin-index"
DB_PATH = INDEX_DIR / "index.db"

# İndeksleme dışında bırakılacak sistem/arşiv klasörleri
SKIP_DIRS = {
    ".git",
    ".obsidian",
    ".agents",
    ".claude",
    ".playwright-mcp",
    ".beyin-index",
    "99-arsiv",
    "__pycache__",
    "node_modules",
}


def get_db() -> sqlite3.Connection:
    """Veritabanı bağlantısını açar ve gerekli FTS5 tablolarını oluşturur."""
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT
        );
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS docs (
            rel_path TEXT PRIMARY KEY,
            title TEXT,
            mtime REAL,
            size INTEGER,
            tarih TEXT,
            alan TEXT,
            proje TEXT,
            durum TEXT,
            hassasiyet TEXT
        );
        """
    )
    conn.execute(
        """
        CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
            rel_path UNINDEXED,
            title,
            body,
            tokenize = 'unicode61 remove_diacritics 2'
        );
        """
    )
    return conn


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Dosya başındaki YAML frontmatter alanlarını ayırır."""
    meta = {"tarih": "", "alan": "", "proje": "", "durum": "", "hassasiyet": "normal"}
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, flags=re.DOTALL)
    if not m:
        return meta, text
    fm_block, body = m.group(1), m.group(2)
    for line in fm_block.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            k = k.strip().lower()
            v = v.strip().strip('"').strip("'")
            if k in meta:
                meta[k] = v
    return meta, body


def extract_title(body: str, fallback: str) -> str:
    """İlk Markdown # başlığını çeker; yoksa dosya adını kullanır."""
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("# "):
            return s[2:].strip()
    return fallback


def iter_markdown_files(include_archive: bool = False):
    """Vault içindeki indekslenecek .md dosyalarını dolaşır."""
    skip = set(SKIP_DIRS)
    if include_archive:
        skip.discard("99-arsiv")

    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = [d for d in dirs if d not in skip]
        for fname in files:
            if fname.lower().endswith(".md"):
                yield Path(root) / fname


def cmd_sync(include_archive: bool = False) -> None:
    """Değişen veya yeni eklenen Markdown dosyalarını SQLite FTS5'e senkronlar."""
    conn = get_db()
    cur = conn.cursor()

    existing = {
        row[0]: (row[1], row[2])
        for row in cur.execute("SELECT rel_path, mtime, size FROM docs").fetchall()
    }
    seen = set()
    added_or_updated = 0

    for path in iter_markdown_files(include_archive=include_archive):
        rel_path = path.relative_to(VAULT_ROOT).as_posix()
        seen.add(rel_path)
        stat = path.stat()
        mtime, size = stat.st_mtime, stat.st_size

        # Değişmemiş dosyayı tekrar okuma
        if rel_path in existing and existing[rel_path] == (mtime, size):
            continue

        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue

        fm, body = parse_frontmatter(raw)
        title = extract_title(body, path.stem)

        cur.execute(
            """
            INSERT OR REPLACE INTO docs
                (rel_path, title, mtime, size, tarih, alan, proje, durum, hassasiyet)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                rel_path,
                title,
                mtime,
                size,
                fm["tarih"],
                fm["alan"],
                fm["proje"],
                fm["durum"],
                fm["hassasiyet"],
            ),
        )
        cur.execute("DELETE FROM docs_fts WHERE rel_path = ?", (rel_path,))
        cur.execute(
            "INSERT INTO docs_fts (rel_path, title, body) VALUES (?, ?, ?)",
            (rel_path, title, body),
        )
        added_or_updated += 1

    # Silinmiş veya taşınmış dosyaları indeksten temizle
    removed = 0
    for old_path in set(existing.keys()) - seen:
        cur.execute("DELETE FROM docs WHERE rel_path = ?", (old_path,))
        cur.execute("DELETE FROM docs_fts WHERE rel_path = ?", (old_path,))
        removed += 1

    now_str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    cur.execute(
        "INSERT OR REPLACE INTO meta (key, value) VALUES ('last_sync', ?)", (now_str,)
    )
    conn.commit()
    total = cur.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    conn.close()

    print(
        f"Senkron tamamlandi ({now_str}) | Toplam: {total} not | Guncellenen: {added_or_updated} | Temizlenen: {removed}"
    )
    print(f"Indeks konumu: {DB_PATH}")


def build_fts_query(raw_query: str) -> str:
    """Kullanıcının doğal sorgusunu güvenli FTS5 sorgusuna dönüştürür."""
    tokens = re.findall(r"[\wçğıöşüÇĞİÖŞÜñáéíóúÁÉÍÓÚ-]+", raw_query, flags=re.UNICODE)
    if not tokens:
        return ""
    return " AND ".join(f'"{t}"*' for t in tokens)


def cmd_search(query: str, limit: int = 8, chars: int = 280) -> None:
    """SQLite FTS5 üzerinden hızlı ve karakter bütçeli arama yapar."""
    if not DB_PATH.exists():
        cmd_sync()

    conn = get_db()
    fts_q = build_fts_query(query)
    if not fts_q:
        print("Arama sorgusu bos.")
        return

    sql = """
        SELECT
            d.rel_path,
            d.title,
            d.tarih,
            d.hassasiyet,
            snippet(docs_fts, 2, '[', ']', ' ... ', 28) AS kesit
        FROM docs_fts
        JOIN docs d ON d.rel_path = docs_fts.rel_path
        WHERE docs_fts MATCH ?
        ORDER BY bm25(docs_fts, 1.0, 4.0, 1.0)
        LIMIT ?
    """
    rows = conn.execute(sql, (fts_q, limit)).fetchall()
    conn.close()

    if not rows:
        print(f"Sonuc bulunamadi: '{query}'")
        return

    print(f"Arama: '{query}' ({len(rows)} sonuc)\n")
    for idx, (rel_path, title, tarih, hassasiyet, kesit) in enumerate(rows, 1):
        clean_snippet = re.sub(r"\s+", " ", kesit or "").strip()
        if len(clean_snippet) > chars:
            clean_snippet = clean_snippet[:chars].rstrip() + "..."
        badges = []
        if tarih:
            badges.append(tarih)
        if hassasiyet and hassasiyet != "normal":
            badges.append(f"hassasiyet:{hassasiyet}")
        badge_str = f" ({' | '.join(badges)})" if badges else ""
        print(f"{idx}. {title}{badge_str}")
        print(f"   Yol: {rel_path}")
        print(f"   Kesit: {clean_snippet}\n")


def cmd_status() -> None:
    """İndeks durumunu gösterir."""
    if not DB_PATH.exists():
        print("Indeks henuz olusturulmamis. Calistirin: python scripts/beyin-ara.py sync")
        return
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    row = conn.execute("SELECT value FROM meta WHERE key = 'last_sync'").fetchone()
    last_sync = row[0] if row else "bilinmiyor"
    conn.close()
    size_kb = DB_PATH.stat().st_size / 1024
    print(f"Indeks durumu: {total} not | Son senkron: {last_sync} | Boyut: {size_kb:.1f} KB")
    print(f"Konum: {DB_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Yerel SQLite FTS5 Beyin Arama Aracı")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sync = sub.add_parser("sync", help="Markdown dosyalarını indeksle")
    p_sync.add_argument("--arsiv", action="store_true", help="99-arsiv klasörünü de dahil et")

    p_ara = sub.add_parser("ara", help="Notlarda hızlı arama yap")
    p_ara.add_argument("sorgu", help="Aranacak kelimeler")
    p_ara.add_argument("--limit", type=int, default=8, help="En fazla sonuç sayısı")
    p_ara.add_argument("--chars", type=int, default=280, help="Kesit karakter sınırı")

    sub.add_parser("durum", help="İndeks durumunu göster")

    args = parser.parse_args()
    if args.cmd == "sync":
        cmd_sync(include_archive=args.arsiv)
    elif args.cmd == "ara":
        cmd_search(args.sorgu, limit=args.limit, chars=args.chars)
    elif args.cmd == "durum":
        cmd_status()


if __name__ == "__main__":
    main()
