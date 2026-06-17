# Create custom subagents (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/sub-agents> |
| File Mentah | `_raw/create-custom-subagents.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi membuat **custom subagents** di Claude Code — asisten AI terspesialisasi yang menangani jenis tugas tertentu. Pakai subagen ketika side-task akan membanjiri percakapan utama dengan hasil pencarian/log/isi file yang tidak akan dirujuk lagi: subagen mengerjakannya di konteksnya sendiri dan hanya mengembalikan ringkasan. Tiap subagen berjalan di context window sendiri dengan system prompt kustom, akses tool spesifik, dan izin independen. Definisikan subagen kustom saat Anda terus men-spawn worker sejenis dengan instruksi sama.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Create and use specialized AI subagents in Claude Code for task-specific workflows and improved context management.
> >
> > Subagents are specialized AI assistants that handle specific types of tasks. Use one when a side task would flood your main conversation with search results, logs, or file contents you won’t reference again: the subagent does that work in its own context and returns only the summary. Define a custom subagent when you keep spawning the same kind of worker with the same instructions.
> >
> > Each subagent runs in its own context window with a custom system prompt, specific tool access, and independent permissions. When Claude encounters a task that matches a subagent’s description, it delegates to that subagent, which works independently and returns results. To see the context savings in practice, the context window visualization walks through a session where a subagent handles research in its own separate window.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/claude-code/sub-agents>*