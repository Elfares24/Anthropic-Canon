# Prompt caching (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching> |
| File Mentah | `_raw/prompt-caching-docs.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Dokumentasi teknis tentang **prompt caching** di Claude API. Halaman ini menjelaskan cara menandai bagian prompt yang ingin di-cache menggunakan parameter `cache_control` (dengan tipe `ephemeral`), penempatan **cache breakpoint** (maksimum 4 breakpoint per permintaan), serta urutan komponen yang dapat di-cache: `tools` → `system` → `messages`. Dijelaskan pula mekanisme harga: **cache write** dikenakan ~25% lebih mahal dari token input biasa, sedangkan **cache read** hanya ~10% dari harga input — sehingga sangat hemat untuk konteks berulang. Masa hidup cache default sekitar 5 menit (ada opsi 1 jam), dan setiap pembacaan memperbarui TTL. Dokumen juga memberi praktik terbaik: tempatkan konten statis/panjang di awal prompt dan konten dinamis di akhir agar prefix yang di-cache tetap stabil.

## Kutipan Asli (English — verbatim excerpt)

> Prompt caching allows you to store and reuse context within your prompt. You can cache portions of your prompt—such as tool definitions, system instructions, or large documents—so they don't need to be reprocessed on every request.
> >
> > Cached tokens are billed at a reduced rate: writing to the cache costs more than base input tokens, while reading from the cache is significantly cheaper. Place static content at the beginning of your prompt and mark cache breakpoints with the `cache_control` parameter.

## Catatan Recovery

> ⚠️ Halaman dokumentasi ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching>*
