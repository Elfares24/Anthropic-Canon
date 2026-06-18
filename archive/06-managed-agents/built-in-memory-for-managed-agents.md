# Built-in memory for Claude Managed Agents

| Metadata | Nilai |
|---|---|
| Kategori | Claude Managed Agents |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-04-23 |
| Sumber (Source) | <https://claude.com/blog/claude-managed-agents-memory> |
| File Mentah | `_raw/built-in-memory-for-managed-agents.txt` |

## Ringkasan (Bahasa Indonesia)

**Memory** pada Claude Managed Agents kini public beta — agen bisa belajar dari tiap sesi memakai memory layer yang dioptimasi-intelijensi yang menyeimbangkan performa & fleksibilitas. Karena memory disimpan sebagai file, developer bisa mengekspornya, mengelolanya via API, dan menjaga kontrol penuh atas apa yang agen pertahankan. Managed Agents memadukan infrastruktur produksi dengan harness yang di-tune; memory memperluasnya, dioptimasi terhadap benchmark internal untuk agen berjalan-lama yang membaik lintas sesi dan berbagi pembelajaran satu sama lain. Memory paling efektif saat dibangun di atas tools yang sudah dipakai agen.

## Kutipan Asli (English — verbatim excerpt)

> Memory on Claude Managed Agents is available today in public beta. Your agents can now learn from every session, using an intelligence-optimized memory layer that balances performance with flexibility. Because memories are stored as files, developers can export them, manage them via the API, and keep full control over what agents retain.
> >
> > Managed Agents pairs production infrastructure with a harness tuned for performance. Memory extends that: it’s optimized against internal benchmarks for long-running agents that improve across sessions and share what they've learned with each other.
> >
> > We've found that agents are most effective with memory when it builds on the tools they already use. Memory on Managed Agents mounts directly onto a filesystem, so Claude can rely on the same bash and code execution capabilities that make it effective at agentic tasks. With filesystem-based memory, our latest models save more comprehensive, well-organized memories and are more discerning about what to remember for a given task.

---
*Sumber resmi: <https://claude.com/blog/claude-managed-agents-memory>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
