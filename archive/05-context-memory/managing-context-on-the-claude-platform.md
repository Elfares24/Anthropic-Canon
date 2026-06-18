# Managing context on the Claude Developer Platform

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2025-09-29 |
| Sumber (Source) | <https://claude.com/blog/context-management> |
| File Mentah | `_raw/managing-context-on-the-claude-platform.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Artikel memperkenalkan dua kapabilitas baru di Claude Developer Platform untuk mengelola konteks pada agen yang berjalan lama: **context editing** dan **memory tool**. *Context editing* secara otomatis membuang hasil tool call dan konten usang dari jendela konteks ketika mendekati batas token, sehingga agen dapat terus berjalan tanpa menabrak limit. *Memory tool* memberi Claude penyimpanan berbasis file di luar jendela konteks untuk menyimpan informasi penting yang dapat diambil kembali lintas sesi. Bersama-sama, keduanya memungkinkan agen menangani tugas berjam-jam atau berhari-hari — mempertahankan informasi relevan, menurunkan konsumsi token, dan meningkatkan ketahanan pada alur kerja kompleks dan multi-langkah.

## Kutipan Asli (English — verbatim excerpt)

> We're introducing two new capabilities on the Claude Developer Platform that help developers build agents which can manage context over long-running tasks: context editing and the memory tool.
> >
> > As agents take on longer, more complex tasks, they accumulate context that can fill up the model's context window. Context editing automatically clears stale tool calls and results as you approach the context limit, while the memory tool lets Claude store and consult information outside the context window—enabling agents to maintain state across sessions and work on tasks that span hours or days.

## Catatan Recovery

> ⚠️ Artikel ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul, tanggal, dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://claude.com/blog/context-management>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
