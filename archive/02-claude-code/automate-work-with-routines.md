# Automate work with routines (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/routines> |
| File Mentah | `_raw/automate-work-with-routines.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi **routines** untuk Claude Code on the web — menjalankan Claude Code di mode autopilot. Sebuah routine adalah konfigurasi tersimpan (prompt + repo + connectors) yang dipaketkan sekali dan dijalankan otomatis di infrastruktur cloud Anthropic. Tiap routine bisa punya satu/lebih trigger: **Scheduled** (cadence berulang seperti hourly/nightly/weekly atau sekali di waktu tertentu), **API** (on-demand), dan reaksi terhadap event GitHub. Masih research preview — perilaku, limit, dan API surface dapat berubah.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Put Claude Code on autopilot. Define routines that run on a schedule, trigger on API calls, or react to GitHub events from Anthropic-managed cloud infrastructure.
> >
> > Routines are in research preview. Behavior, limits, and the API surface may change.
> >
> > A routine is a saved Claude Code configuration: a prompt, one or more repositories, and a set of connectors, packaged once and run automatically. Routines execute on Anthropic-managed cloud infrastructure, so they keep working when your laptop is closed.
> >
> > Scheduled: run on a recurring cadence like hourly, nightly, or weekly, or once at a specific future time
> >
> > API: trigger on demand by sending an HTTP POST to a per-routine endpoint with a bearer token
> >
> > GitHub: run automatically in response to repository events such as pull requests or releases
> >
> > A single routine can combine triggers. For example, a PR review routine can run nightly, trigger from a deploy script, and also react to every new PR.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/claude-code/routines>*