# Claude & Anthropic — Canonical Archive

> Arsip kanonik terstruktur dari **dokumentasi, blog, cookbook, dan halaman produk resmi** ekosistem **Claude & Anthropic** (claude.com, anthropic.com/news, docs.anthropic.com, modelcontextprotocol.io, GitHub).
> Tiap artikel dirangkum dalam **Bahasa Indonesia**, dengan **kutipan asli tetap Bahasa Inggris** + tautan ke sumber resmi.

## Tentang Proyek

| Metadata | Nilai |
|---|---|
| **Nama repo** | `claude-anthropic-canonical-archive` |
| **Total artikel** | **86 artikel** |
| **Kategori** | 9 kategori terstruktur |
| **Kebijakan bahasa** | Ringkasan Bahasa Indonesia; kutipan asli Bahasa Inggris (verbatim) |
| **Doctrine** | **PUBLIC-SAFE** — file token/kredensial & bundle skill internal **dikecualikan** |
| **Batch** | Batch 1 (fondasi arsip) |

## Struktur Repo

```
claude-anthropic-canonical-archive/
├── README.md                  # Dokumen ini
├── INDEX.md                   # Daftar lengkap seluruh artikel per kategori
├── archive/                   # Artikel terstruktur per kategori
│   ├── 01-agent-fundamentals/        # Fundamental Agen AI & Pola Arsitektur (5)
│   ├── 02-claude-code/               # Claude Code / Agentic Coding (25)
│   ├── 03-skills/                    # Agent Skills (11)
│   ├── 04-mcp/                       # Model Context Protocol & Connectors (5)
│   ├── 05-context-memory/            # Context, Memory & Prompt Caching (6)
│   ├── 06-managed-agents/            # Claude Managed Agents (6)
│   ├── 07-platform-api/              # Claude Developer Platform & API (12)
│   ├── 08-enterprise-security-legal/ # Enterprise, Security & Legal (10)
│   └── 09-cowork-productivity/       # Claude Cowork & Produktivitas (6)
├── _raw/                      # Teks mentah (verbatim) tiap artikel (86 file .txt)
└── _scripts/
    ├── build_archive.py       # Generator arsip (self-healing)
    └── manifest.json          # Manifest terstruktur (slug, kategori, sumber, tanggal)
```

Setiap file artikel `.md` berisi:
1. **Judul** (resmi, Bahasa Inggris)
2. **Tabel metadata** — kategori, jenis sumber, tanggal publikasi, URL sumber, file mentah
3. **Ringkasan (Bahasa Indonesia)** — sintesis yang mudah dipahami
4. **Kutipan Asli (English — verbatim excerpt)** — petikan langsung dari sumber
5. **Tautan sumber resmi**

## Kategori

| # | Kategori | Artikel | Index |
|---|---|---|---|
| 01 | Fundamental Agen AI & Pola Arsitektur | 5 | [📂](./archive/01-agent-fundamentals/) |
| 02 | Claude Code (Agentic Coding) | 25 | [📂](./archive/02-claude-code/) |
| 03 | Agent Skills | 11 | [📂](./archive/03-skills/) |
| 04 | Model Context Protocol (MCP) & Connectors | 5 | [📂](./archive/04-mcp/) |
| 05 | Context, Memory & Prompt Caching | 6 | [📂](./archive/05-context-memory/) |
| 06 | Claude Managed Agents | 6 | [📂](./archive/06-managed-agents/) |
| 07 | Claude Developer Platform & API | 12 | [📂](./archive/07-platform-api/) |
| 08 | Enterprise, Security & Legal | 10 | [📂](./archive/08-enterprise-security-legal/) |
| 09 | Claude Cowork & Produktivitas | 6 | [📂](./archive/09-cowork-productivity/) |

👉 Lihat **[INDEX.md](./INDEX.md)** untuk daftar lengkap semua 86 artikel dengan tautan langsung.

## Cara Pakai

- **Menjelajah**: buka [INDEX.md](./INDEX.md) atau folder kategori di `archive/`.
- **Membaca artikel**: tiap `.md` self-contained (ringkasan ID + kutipan EN + sumber).
- **Membaca sumber mentah**: lihat `_raw/<slug>.txt`.
- **Regenerasi arsip**: `python3 _scripts/build_archive.py` (membaca artikel `.md` & menyusun ulang struktur + index + manifest).

## Doctrine PUBLIC-SAFE (Keamanan)

File berikut **sengaja DIKECUALIKAN** dari arsip publik:

| File / Pola | Alasan |
|---|---|
| `hrmss.agntt*.txt` | Berisi token / kredensial Hugging Face — dikecualikan demi keamanan |
| `dff.gnspark*.txt` | Index daftar file upload (bukan artikel) — referensi internal |
| `buultt.boot.sh*.txt` | Listing bundle/boot internal SparkMind — bukan dokumen Anthropic |
| `sovereign-*.zip`, `*.zip` | Bundle skill internal — dikecualikan dari arsip publik |

## Catatan & Atribusi

- Semua konten adalah milik **Anthropic / Claude** dan sumbernya. Arsip ini bersifat **referensi/pendidikan** dengan atribusi sumber penuh pada tiap artikel.
- Ringkasan Bahasa Indonesia adalah sintesis untuk memudahkan pemahaman; **kutipan asli Bahasa Inggris bersifat verbatim** untuk menjaga keakuratan.

---
*Di-generate otomatis oleh `_scripts/build_archive.py`. Batch 1 — fondasi arsip kanonik.*

## Audit Link (2026-06-18)

Audit tautan sumber dilakukan 2026-06-18 dengan `curl` batch (HTTP status) terhadap **86 URL** di `manifest.json`.

- **31 URL** OK (docs.anthropic.com, modelcontextprotocol.io, github.com, beberapa anthropic.com/news)
- **55 URL** mati (HTTP 404) — mayoritas `anthropic.com/news/*` karena **blog resmi pindah domain** ke `claude.com/blog/*`.
- **55/55 berhasil di-remap** ke URL resmi hidup melalui pencocokan judul terhadap `claude.com/sitemap.xml` (668 entri `/blog/`) + verifikasi `curl` 200.

Domain tujuan remap:

| Domain | Jumlah | Keterangan |
|---|---|---|
| `claude.com/blog` | 53 | Blog produk resmi (pindahan dari anthropic.com/news) |
| `code.claude.com/docs` | 1 | Dokumentasi Claude Code |
| `platform.claude.com/docs` | 1 | Dokumentasi platform / Help Center |

Tidak ada link yang ditinggalkan mati. Tidak ada `<!-- TODO: verify -->` yang dipasang karena semua versi hidup ditemukan. Tiap file artikel yang di-remap diberi komentar HTML `<!-- Link diperbarui 2026-06-18: ... -->` di bagian akhir.
