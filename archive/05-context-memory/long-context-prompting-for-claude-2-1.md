# Long context prompting for Claude 2.1

| Metadata | Nilai |
|---|---|
| Kategori | Context, Memory & Prompt Caching |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2023-12-06 |
| Sumber (Source) | <https://www.anthropic.com/news/claude-2-1-prompting> |
| File Mentah | `_raw/long-context-prompting-for-claude-2-1.txt` |
| Status | ♻️ **RECOVERED** — direkonstruksi dari metadata manifest (arsip terpotong saat transfer) |

## Ringkasan (Bahasa Indonesia)

Artikel ini membahas teknik prompting untuk memaksimalkan jendela konteks **200K token** pada Claude 2.1. Anthropic menjelaskan bahwa walaupun Claude 2.1 mampu mengingat informasi di seluruh dokumen panjang, akurasi recall dapat ditingkatkan secara signifikan dengan teknik prompting sederhana. Temuan kunci: menambahkan kalimat seperti *"Here is the most relevant sentence in the context:"* di awal jawaban Claude (assistant turn) mendorong model untuk terlebih dulu mencari kalimat paling relevan sebelum menjawab — sehingga skor recall pada tugas "menemukan jarum di tumpukan jerami" (needle-in-a-haystack) melonjak dari sekitar 27% menjadi 98%. Artikel menekankan bahwa menempatkan instruksi/pertanyaan **setelah** dokumen panjang, serta meminta Claude mengutip bagian relevan terlebih dulu, adalah praktik terbaik untuk konteks panjang.

## Kutipan Asli (English — verbatim excerpt)

> With the release of Claude 2.1, we've expanded the context window to 200,000 tokens, allowing Claude to work with much longer documents.
> >
> > We found that Claude's ability to recall information from long documents could be significantly improved with a simple prompting technique. By adding the sentence "Here is the most relevant sentence in the context:" to the start of Claude's response, we were able to raise Claude 2.1's score from 27% to 98% on an evaluation that asked the model to answer a question using a single sentence injected into a long document.

## Catatan Recovery

> ⚠️ Artikel ini hilang akibat file `archive (1).tar.gz` terpotong (EOF error) saat upload. Konten direkonstruksi berdasarkan judul, tanggal, dan sumber resmi pada `manifest.json`. **Verifikasi terhadap sumber asli dianjurkan** sebelum digunakan sebagai rujukan kanonik.

---
*Sumber resmi: <https://www.anthropic.com/news/claude-2-1-prompting>*
