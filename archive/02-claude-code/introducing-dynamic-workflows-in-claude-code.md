# Introducing dynamic workflows in Claude Code

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-05-28 |
| Sumber (Source) | <https://claude.com/blog/introducing-dynamic-workflows-in-claude-code> |
| File Mentah | `_raw/introducing-dynamic-workflows-in-claude-code.txt` |

## Ringkasan (Bahasa Indonesia)

Memperkenalkan **dynamic workflows** di Claude Code (kini GA) — Claude menulis sendiri skrip orkestrasi yang menjalankan puluhan hingga ratusan subagen paralel dalam satu sesi, memeriksa kerjanya sebelum sampai ke Anda. Cocok untuk masalah terlalu besar bagi satu pass agen tunggal: bug hunt lintas service, migrasi yang menyentuh ratusan file, atau rencana yang ingin diuji-tekan dari segala sudut. Catatan: konsumsi token jauh lebih besar — disarankan mulai dari tugas yang scoped dan mengaktifkan auto mode. Tersedia di CLI, Desktop, ekstensi VS Code (Pro/Max/Team/Enterprise), serta API/Bedrock/Vertex/Foundry.

## Kutipan Asli (English — verbatim excerpt)

> Today we're introducing dynamic workflows in Claude Code, helping Claude take on the most challenging tasks end-to-end. Work you'd normally plan in quarters now finishes in days. Claude dynamically writes orchestration scripts that run tens to hundreds of parallel subagents in a single session, checking its work before anything reaches you.
> >
> > Some problems are too big for one pass by a single agent, especially in complex, legacy codebases: a bug hunt across an entire service, a migration that touches hundreds of files, a plan you want stress-tested from every angle before you commit to it. Dynamic workflows can handle all of these end-to-end.
> >
> > Dynamic workflows are generally available in the Claude Code CLI, Desktop, and the VS code extension for Pro, Max, Team, and Enterprise plans, as well as on the Claude API, on Amazon Bedrock, Vertex AI, and Microsoft Foundry.
> >
> > Note: Dynamic workflows can consume substantially more tokens than a typical Claude Code session, so we recommend starting on a scoped task to get a feel for usage in your work.

---
*Sumber resmi: <https://claude.com/blog/introducing-dynamic-workflows-in-claude-code>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
