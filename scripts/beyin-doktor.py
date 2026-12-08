# -*- coding: utf-8 -*-
r"""
Basit Sistem ve Wiki Sağlık Kontrolü (Doktor) — İkinci Beyin
Token harcamadan 1 saniyede şunları kontrol eder:
1. 00-inbox/ bekleyen dosya sayısı
2. Kırık [[wikilink]] bağlantıları (30-wiki/ ve 10-projeler/)
3. Dosya adı tarih formatı (YYYY-MM-DD yerine DD-MM-YYYY olmalı)
4. Çekirdek dosya şişkinlik uyarısı (GEMINI.md, son-oturum.md, SKILL.md)
5. Yerel SQLite arama indeksinin durumu
"""

import os
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

VAULT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = VAULT_ROOT / ".beyin-index" / "index.db"

SKIP_DIRS = {".git", ".obsidian", ".agents", ".claude", ".playwright-mcp", ".beyin-index", "99-arsiv", "__pycache__"}


def check_inbox() -> list[str]:
    """00-inbox/ içindeki bekleyen dosyaları sayar."""
    inbox = VAULT_ROOT / "00-inbox"
    if not inbox.exists():
        return ["00-inbox/ klasoru bulunamadi."]
    files = [p.name for p in inbox.iterdir() if p.is_file() and p.name != ".gitkeep"]
    if not files:
        return ["[OK] 00-inbox/ temiz (0 bekleyen dosya)."]
    return [f"[UYARI] 00-inbox/ icinde {len(files)} bekleyen dosya var: {', '.join(files[:5])}"]


def check_wikilinks() -> list[str]:
    """30-wiki/ ve 10-projeler/ içindeki kırık [[wikilink]] referanslarını bulur."""
    all_stems = set()
    all_rel_no_ext = set()

    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            p = Path(root) / f
            all_stems.add(p.stem.lower())
            rel = p.relative_to(VAULT_ROOT).with_suffix("").as_posix().lower()
            all_rel_no_ext.add(rel)

    broken = []
    link_re = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")

    for target_dir in ["30-wiki", "10-projeler"]:
        base = VAULT_ROOT / target_dir
        if not base.exists():
            continue
        for md in base.rglob("*.md"):
            try:
                text = md.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for match in link_re.finditer(text_no_code):
                target = match.group(1).strip()
                norm = target.lower().replace("\\", "/").removesuffix(".md")
                stem = Path(norm).name
                if norm not in all_rel_no_ext and stem not in all_stems:
                    rel_src = md.relative_to(VAULT_ROOT).as_posix()
                    broken.append(f"  - {rel_src} -> [[{target}]]")

    if not broken:
        return ["[OK] Kirik [[wikilink]] bulunamadi."]
    out = [f"[UYARI] {len(broken)} kirik [[wikilink]] bulundu (ilk 10):"]
    out.extend(broken[:10])
    return out


def check_date_filenames() -> list[str]:
    """YYYY-MM-DD ile başlayan yanlış tarihli dosya adlarını yakalar."""
    bad = []
    iso_re = re.compile(r"^\d{4}-\d{2}-\d{2}-")
    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith(".md") and iso_re.match(f):
                rel = (Path(root) / f).relative_to(VAULT_ROOT).as_posix()
                bad.append(f"  - {rel}")
    if not bad:
        return ["[OK] Dosya adlarinda YYYY-MM-DD ihlali yok (DD-MM-YYYY uyumlu)."]
    out = [f"[UYARI] {len(bad)} dosyada YYYY-MM-DD formati var (ilk 10):"]
    out.extend(bad[:10])
    return out


def check_bloat() -> list[str]:
    """Çekirdek talimat ve skill dosyalarının aşırı uzayıp uzamadığını denetler."""
    limits = [
        (VAULT_ROOT / "GEMINI.md", 80),
        (VAULT_ROOT / "CLAUDE.md", 80),
        (VAULT_ROOT / "00-profil" / "son-oturum.md", 40),
        (VAULT_ROOT / "00-profil" / "ben.md", 50),
    ]
    warnings = []
    for path, max_lines in limits:
        if path.exists():
            lines = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
            if lines > max_lines:
                warnings.append(f"  - {path.relative_to(VAULT_ROOT).as_posix()}: {lines} satir (sinir: {max_lines})")

    skills_dirs = [VAULT_ROOT / ".claude" / "skills", VAULT_ROOT / ".agents" / "skills"]
    skill_count = 0
    seen_skills = set()
    for skills_dir in skills_dirs:
        if skills_dir.exists():
            for skill_md in skills_dir.glob("*/SKILL.md"):
                skill_name = skill_md.parent.name
                if skill_name not in seen_skills:
                    seen_skills.add(skill_name)
                    skill_count += 1
                lines = len(skill_md.read_text(encoding="utf-8", errors="replace").splitlines())
                if lines > 60:
                    warnings.append(f"  - {skill_md.relative_to(VAULT_ROOT).as_posix()}: {lines} satir (sinir: 60)")

    if not warnings:
        return [f"[OK] Cekirdek dosyalar ve {skill_count} skill sade durumda."]
    return [f"[UYARI] Siskin cekirdek dosya tespit edildi ({skill_count} skill):"] + warnings


def check_index() -> list[str]:
    """Yerel SQLite arama indeksinin durumunu kontrol eder."""
    if not DB_PATH.exists():
        return ["[UYARI] SQLite arama indeksi yok. Calistirin: python scripts/beyin-ara.py sync"]
    try:
        conn = sqlite3.connect(str(DB_PATH))
        total = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
        row = conn.execute("SELECT value FROM meta WHERE key = 'last_sync'").fetchone()
        last_sync = row[0] if row else "bilinmiyor"
        conn.close()
        return [f"[OK] SQLite indeks hazir ({total} not | Son senkron: {last_sync})."]
    except sqlite3.Error as exc:
        return [f"[HATA] SQLite indeks okunamadi: {exc}"]


def check_secrets() -> list[str]:
    """Markdown dosyalarında olası IBAN veya API anahtarı sızıntısını tarar."""
    patterns = [
        ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{12,30}\b")),
        ("API-Key", re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{35})\b")),
    ]
    hits = []
    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and d != "ham-belgeler"]
        for f in files:
            if not f.endswith(".md"):
                continue
            p = Path(root) / f
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for label, rx in patterns:
                if rx.search(text):
                    rel = p.relative_to(VAULT_ROOT).as_posix()
                    hits.append(f"  - [{label}] {rel}")
    if not hits:
        return ["[OK] Hassas veri (IBAN / API key) sizintisi bulunamadi."]
    return [f"[UYARI] {len(hits)} dosyada olasi hassas veri tespit edildi:"] + hits[:10]


def main() -> None:
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    print(f"=== Beyin Doktoru ({now}) ===\n")
    sections = [
        check_inbox(),
        check_bloat(),
        check_secrets(),
        check_index(),
        check_date_filenames(),
        check_wikilinks(),
    ]
    for lines in sections:
        for line in lines:
            print(line)


if __name__ == "__main__":
    main()
