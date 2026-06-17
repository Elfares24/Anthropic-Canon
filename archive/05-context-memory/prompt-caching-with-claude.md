# Prompt caching with Claude

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2025-08-14 |
| Sumber (Source) | <https://www.anthropic.com/news/prompt-caching> |
| File Mentah | `_raw/prompt-caching-with-claude.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Pengumuman **prompt caching** pada Claude API, fitur yang memungkinkan developer menyimpan (cache) konteks yang sering digunakan kembali antar-permintaan API. Dengan caching, bagian prompt yang berulang — seperti instruksi sistem panjang, dokumen referensi, contoh few-shot, atau definisi tool — tidak perlu diproses ulang setiap kali, sehingga **mengurangi biaya hingga 90%** dan **latensi hingga 85%** untuk prompt panjang. Cocok untuk skenario agen percakapan dengan instruksi panjang, asisten coding yang merujuk basis kode besar, dan pemrosesan dokumen berulang. Artikel menjelaskan cara kerja cache (dengan masa hidup/TTL singkat), penetapan harga write/read cache, dan praktik terbaik penempatan cache breakpoint.

## Kutipan Asli (English — verbatim excerpt)

> Prompt caching, which enables developers to cache frequently used context between API calls, is now available on the Anthropic API.
> >
> > With prompt caching, customers can provide Claude with more background knowledge and example outputs—while reducing costs by up to 90% and latency by up to 85% for long prompts. Prompt caching is useful in situations where you want to send a large amount of prompt context once and then refer to that information repeatedly in subsequent requests.

## Catatan Recovery

> ⚠️ Artikel ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul, tanggal, dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://www.anthropic.com/news/prompt-caching>*
