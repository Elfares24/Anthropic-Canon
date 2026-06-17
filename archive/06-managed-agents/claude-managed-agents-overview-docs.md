# Claude Managed Agents overview (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Managed Agents |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/managed-agents/overview> |
| File Mentah | `_raw/claude-managed-agents-overview-docs.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi ikhtisar **Claude Managed Agents** — Anthropic menawarkan dua cara membangun dengan Claude: **Messages API** (akses prompting model langsung, untuk agent loop kustom & kontrol fine-grained) dan **Claude Managed Agents** (harness agen pre-built yang configurable, berjalan di infrastruktur terkelola, terbaik untuk tugas berjalan-lama & kerja asinkron). Alih-alih membangun agent loop/tool execution/runtime sendiri, Anda mendapat environment terkelola penuh di mana Claude bisa membaca file, menjalankan perintah, browsing web, dan eksekusi kode secara aman. Harness mendukung prompt caching bawaan, compaction, dan optimasi performa lain.

## Kutipan Asli (English — verbatim excerpt)

> Pre-built, configurable agent harness that runs in managed infrastructure. Best for long-running tasks and asynchronous work.
> >
> > Anthropic offers two ways to build with Claude, each suited to different use cases:
> >
> > What it is	Direct model prompting access	Pre-built, configurable agent harness that runs in managed infrastructure
> >
> > Best for	Custom agent loops and fine-grained control	Long-running tasks and asynchronous work
> >
> > Claude Managed Agents provides the harness and infrastructure for running Claude as an autonomous agent. Instead of building your own agent loop, tool execution, and runtime, you get a fully managed environment where Claude can read files, run commands, browse the web, and execute code securely. The harness supports built-in prompt caching, compaction, and other performance optimizations for high-quality, efficient agent outputs.
> >
> > Claude Managed Agents is also available on Claude Platform on AWS, with some differences in feature availability and session behavior. See Claude Managed Agents in the Claude Platform on AWS guide.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/managed-agents/overview>*