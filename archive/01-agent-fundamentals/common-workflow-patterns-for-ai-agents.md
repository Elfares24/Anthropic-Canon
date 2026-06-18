# Common workflow patterns for AI agents—and when to use them

| Metadata | Nilai |
|---|---|
| Kategori | Fundamental Agen AI & Pola Arsitektur |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-03-05 |
| Sumber (Source) | <https://claude.com/blog/common-workflow-patterns-for-ai-agents-and-when-to-use-them> |
| File Mentah | `_raw/common-workflow-patterns-for-ai-agents.txt` |

## Ringkasan (Bahasa Indonesia)

Panduan praktis tentang tiga pola workflow agen yang paling sering muncul di produksi: **Sequential** (tugas berurutan, B butuh output A — cocok untuk pipeline data & siklus draft-review-polish, trade-off: latensi bertambah), **Parallel** (tugas independen dijalankan serentak — cocok untuk evaluasi multi-dimensi, code review, analisis dokumen, trade-off: biaya lebih tinggi + butuh strategi agregasi), dan **Evaluator-optimizer** (loop iteratif untuk output yang butuh penyempurnaan — cocok untuk dokumentasi teknis & komunikasi pelanggan, trade-off: penggunaan token berlipat). Inti pesan: workflow tidak menggantikan otonomi agen, tapi membentuk *di mana* dan *bagaimana* agen menerapkannya. Pilih pola paling sederhana yang berfungsi, lalu kombinasikan/nesting sesuai kebutuhan.

## Kutipan Asli (English — verbatim excerpt)

> Practical guidance on how to structure agent tasks using three common workflow patterns, with tradeoffs and benefits for each.
> >
> > AI agents make decisions autonomously, and workflows are how you bring structure to that autonomy. They establish execution patterns that channel agent capabilities toward complex problems requiring coordinated steps, predictable outcomes, and orchestrated timing.
> >
> > When you need multiple agents working together, the real decision is which pattern fits your problem.
> >
> > We've worked with dozens of teams building AI agents, and in production, three patterns cover the vast majority of use cases: sequential, parallel, and evaluator-optimizer.
> >
> > Each solves different problems, and picking the wrong one costs you in latency, tokens, or reliability. This piece breaks down all three, with guidance on when each fits and how to combine them.
> >
> > Think of a manufacturing assembly line: each station has a skilled worker making decisions about their specific tasks, but the overall flow is designed ahead of time—even when individual steps involve dynamic decisions like routing or retries.

---
*Sumber resmi: <https://claude.com/blog/common-workflow-patterns-for-ai-agents-and-when-to-use-them>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
