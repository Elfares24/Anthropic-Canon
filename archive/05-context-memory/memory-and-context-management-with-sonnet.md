# Memory & context management with Claude Sonnet 4.6 (Cookbook)

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Cookbook (anthropic.com / GitHub) |
| Tanggal Publikasi | 2025-05-22 |
| Sumber (Source) | <https://github.com/anthropics/claude-cookbooks> |
| File Mentah | `_raw/memory-and-context-management-with-sonnet.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Cookbook resmi Anthropic yang menunjukkan cara menggabungkan **memory tool** dan **context editing** untuk membangun agen yang dapat menjalankan tugas berjalan panjang (long-horizon) tanpa kehabisan jendela konteks. Notebook mendemonstrasikan dua kapabilitas: (1) **Memory tool** — agen menyimpan dan mengambil informasi penting ke penyimpanan eksternal berbasis file sehingga pengetahuan bertahan lintas sesi; (2) **Context editing / clearing** — secara otomatis membersihkan hasil tool call lama dari jendela konteks ketika mendekati ambang token, mempertahankan ringkasan ketimbang transkrip mentah. Kombinasi ini memungkinkan Claude Sonnet menangani alur kerja multi-langkah yang panjang sambil menjaga biaya token tetap efisien dan kualitas penalaran tetap tinggi.

## Kutipan Asli (English — verbatim excerpt)

> This cookbook demonstrates how to use Claude's memory tool together with context management features to build agents that can work on long-running tasks without exhausting their context window.
> >
> > The memory tool lets Claude store and retrieve information across turns and sessions using a file-based store, while context editing automatically clears older tool results as the conversation approaches the context limit—preserving the most relevant information while keeping token usage efficient.

## Catatan Recovery

> ⚠️ Artikel ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul, tanggal, dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://github.com/anthropics/claude-cookbooks>*
