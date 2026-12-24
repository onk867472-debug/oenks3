# Prompt Lengkap — Awesome LLM Apps Architecture

Gunakan repositori referensi https://github.com/Shubhamsaboo/awesome-llm-apps (Apache 2.0, AI agents, skills, dan RAG apps berbasis Gemini, OpenAI GPT, Claude, dan model open-source) sebagai acuan arsitektur.

## Konteks Proyek Unggulan (Featured Projects)
- **ExcaliFlow Live** — You talk. It draws.
- **Insurance Claim Live Agent Team** — From call to claim.
- **Open Capture** — Your PR, in motion.
- **Self-Improving Agent Skills** — Test. Tweak. Repeat.
- **OpenBot Proactive AI Agent** — open-source GrokBot-style agent.
- **Always-on HN Briefing Agent** — Hacker News before coffee.

## Tugas Utama
Bangun `[NAMA_PROYEK_ANDA]` dengan pola modular dan self-contained seperti di `awesome-llm-apps`:
1. **Pisahkan lapisan arsitektur:** entry point (UI/CLI/API), orchestration (agent/workflow/tool routing/memory), dan capability (LLM client, retrieval/RAG, MCP/plugin).
2. **Multi-provider ready:** dukung Gemini, OpenAI, Anthropic Claude, atau model lokal/open-source melalui environment variables (`.env`), tanpa mengunci ke satu provider.
3. **Executable & Self-contained:** sertakan kode yang langsung bisa dijalankan, validasi input, penanganan error, serta mode `--self-test` untuk CI.
4. **CI & Security Hygiene:** sertakan `.github/workflows/main.yml` untuk verifikasi sintaks, pengujian dasar, dan pemeriksaan kebocoran secret.
