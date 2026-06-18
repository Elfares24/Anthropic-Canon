# Building multi-agent systems: When and how to use them

| Metadata | Nilai |
|---|---|
| Kategori | Fundamental Agen AI & Pola Arsitektur |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-01-23 |
| Sumber (Source) | <https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them> |
| File Mentah | `_raw/building-multi-agent-systems.txt` |

## Ringkasan (Bahasa Indonesia)

Membahas **kapan** sistem multi-agen benar-benar dibutuhkan vs kapan satu agen lebih baik. Fokus pada pola **orchestrator-subagent** (lead agent men-spawn dan mengelola subagen terspesialisasi). Peringatan penting: multi-agen sering dipakai di situasi yang sebenarnya cukup ditangani satu agen — Anthropic melihat tim menghabiskan berbulan-bulan membangun arsitektur rumit, padahal prompting yang lebih baik pada satu agen memberi hasil setara. Multi-agen biasanya memakai **3–10x lebih banyak token**. Tiga skenario di mana multi-agen konsisten unggul: (1) ketika *context pollution* menurunkan performa, (2) ketika tugas bisa berjalan paralel, (3) ketika spesialisasi memperbaiki pemilihan tool/fokus. Di luar itu, biaya koordinasi melebihi manfaatnya.

## Kutipan Asli (English — verbatim excerpt)

> While single-agent systems handle most enterprise workflows effectively, multi-agent architectures can unlock additional value for your organization. Learn when and how to use them.
> >
> > A multi-agent system is an architecture where multiple LLM instances run with separate conversation contexts, coordinated through code. Multiple coordination patterns exist (agent swarms, capability-based systems, and message bus architectures), but this article focuses on the orchestrator-subagent pattern: a hierarchical model where a lead agent spawns and manages specialized subagents for specific subtasks. This pattern offers a straightforward coordination model and is a good starting point for teams new to multi-agent systems. We'll explore other patterns in detail in our next article.
> >
> > Today, multi-agent systems are often applied in situations where a single agent would perform better, though this calculus continues to evolve as models improve. At Anthropic, we’ve seen teams invest months building elaborate multi-agent architectures only to discover that improved prompting on a single agent achieved equivalent results.

---
*Sumber resmi: <https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
