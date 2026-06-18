# New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults

| Metadata | Nilai |
|---|---|
| Kategori | Claude Managed Agents |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-06-09 |
| Sumber (Source) | <https://claude.com/blog/whats-new-in-claude-managed-agents> |
| File Mentah | `_raw/managed-agents-schedule-and-vaults.txt` |

## Ringkasan (Bahasa Indonesia)

Claude Managed Agents kini bisa **berjalan terjadwal** dan mengakses CLI tools & layanan terautentikasi secara aman lewat **vaults**. Keduanya public beta di Claude Platform. **Scheduled deployment** memberi agen jadwal cron — tiap kali jadwal fire, agen memulai sesi baru & menyelesaikan tugasnya, tanpa scheduler yang harus Anda bangun/host (cocok untuk nightly data sync, weekly compliance scan, daily digest); deployment yang live bisa di-pause/resume/archive. **Vaults** menyimpan environment variable (kredensial) secara aman untuk diakses agen.

## Kutipan Asli (English — verbatim excerpt)

> New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults
> >
> > New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults
> >
> > Starting today, Claude Managed Agents can run on a schedule and securely access CLI tools and other authenticated services. Both features are now available in public beta on the Claude Platform.
> >
> > Agents can now run on a schedule, completing routine work automatically. A scheduled deployment gives an agent a cron schedule. Each time the schedule fires, the agent starts a new session and completes its task, with no scheduler for you to build or host.
> >
> > Use it for recurring work like a nightly data sync, a weekly compliance scan, or a daily digest. Once a deployment is live, you can pause, resume, or archive it at any time, or trigger additional runs on demand.
> >
> > Teams are already using scheduled deployments to automate recurring work:

---
*Sumber resmi: <https://claude.com/blog/whats-new-in-claude-managed-agents>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
