# Context editing (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/build-with-claude/context-editing> |
| File Mentah | `_raw/context-editing-docs.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Dokumentasi resmi tentang fitur **context editing** pada Claude API. Context editing membantu mengelola jendela konteks secara otomatis dengan menghapus hasil tool call lama (stale tool results) ketika percakapan mendekati ambang token tertentu. Dokumen menjelaskan konfigurasi seperti strategi `clear_tool_uses` — termasuk parameter ambang pemicu (trigger), berapa banyak token yang dipertahankan, dan tool mana yang dikecualikan dari pembersihan. Tujuannya: menjaga agar agen berjalan panjang tetap berada dalam batas konteks sambil mempertahankan informasi paling relevan, menurunkan biaya token, dan meningkatkan stabilitas. Fitur ini sering dikombinasikan dengan **memory tool** untuk menyimpan informasi penting di luar konteks sebelum dibersihkan.

## Kutipan Asli (English — verbatim excerpt)

> Context editing automatically removes older content from the context window as a conversation grows, helping you manage long-running agentic sessions without exceeding the context limit.
> >
> > The `clear_tool_uses` strategy clears tool results and tool calls from earlier in the conversation when a configurable token threshold is reached, while letting you keep the most recent results and exclude specific tools from being cleared.

## Catatan Recovery

> ⚠️ Halaman dokumentasi ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/build-with-claude/context-editing>*
