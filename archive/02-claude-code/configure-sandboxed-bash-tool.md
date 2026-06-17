# Configure the sandboxed Bash tool (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/sandboxing> |
| File Mentah | `_raw/configure-sandboxed-bash-tool.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi cara mengonfigurasi **sandboxed Bash tool** di Claude Code yang memberi isolasi filesystem & network untuk eksekusi agen yang lebih aman dan otonom. Alih-alih menyetujui tiap perintah, Anda mendefinisikan file & domain network mana yang boleh disentuh, dan OS menegakkan batas itu untuk setiap perintah Bash dan child-process-nya. Mencakup: mengaktifkan sandbox & cara menyetujui perintah ter-sandbox, mengatur path & domain yang dapat dijangkau, mengombinasikan sandboxing dengan permission rules/mode, dan menegakkan sandboxing di tingkat organisasi.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Learn how Claude Code’s sandboxed Bash tool provides filesystem and network isolation for safer, more autonomous agent execution.
> >
> > The Bash sandbox lets Claude run most shell commands without stopping to ask permission. Instead of approving each command, you define which files and network domains commands can touch, and the operating system enforces that boundary for every Bash command and its child processes.
> >
> > Enable the sandbox and choose how sandboxed commands are approved
> >
> > Combine sandboxing with permission rules and permission modes
> >
> > Enforce sandboxing across an organization with managed settings
> >
> > To compare other isolation approaches such as dev containers, custom containers, and virtual machines, see Sandbox environments. To reduce permission prompts for tools other than Bash, see permission modes.
> >
> > The sandbox is built into Claude Code and runs on macOS, Linux, and WSL2. Native Windows is not supported. On Windows, run Claude Code inside a WSL2 distribution.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/claude-code/sandboxing>*