# Configure the sandboxed Bash tool (Docs, duplikat)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Developer Platform & API |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/sandboxing> |
| File Mentah | `_raw/configure-sandboxed-tools-docs-dup.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi konfigurasi **sandboxed Bash tool** (varian/duplikat dari halaman sandboxing) — memberi isolasi filesystem & network untuk eksekusi agen lebih aman & otonom di Claude Code. Anda mendefinisikan path file & domain network yang boleh disentuh, dan OS menegakkan batas itu untuk tiap perintah Bash & child-process-nya. Mencakup pengaktifan sandbox, pengaturan path/domain, kombinasi dengan permission rules/mode, dan penegakan di tingkat organisasi.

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