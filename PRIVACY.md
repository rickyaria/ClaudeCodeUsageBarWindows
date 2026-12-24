# Privacy policy: AI Usage Bar

*Last updated: 24 December 2026. Publisher: XCALT.*

AI Usage Bar shows how much of your Claude Code allowance you have used, in the
Windows taskbar. It does not collect, send or sell any data.

**What the app reads, on your own computer only**

- `%USERPROFILE%\.claude.json`: the e-mail address and plan of the Claude account
  that is signed in to Claude Code, shown in the app's panel.
- `%USERPROFILE%\.claude\.credentials.json`: the Claude Code sign-in token, used
  only to ask Anthropic for your usage (see Network).
- `%USERPROFILE%\.claude\usage-state.json`: the usage percentages and reset times
  written by the app's own status line hook, used when Anthropic cannot be
  reached.

**What the app writes**

- Its own settings (position, opacity, account labels) in the app's local
  data folder.
- When the Claude Code sign-in token has expired, the renewed token, back into
  `%USERPROFILE%\.claude\.credentials.json` (as Claude Code itself does), so
  Claude Code stays signed in.
- Only when you choose **Connect to Claude Code**: a copy of its status line
  hook in `%USERPROFILE%\.claude\ai-usage-bar\` and the `statusLine` entry in
  `%USERPROFILE%\.claude\settings.json`. A status line you had before is kept
  and restored when you choose **Disconnect from Claude Code**.

**Network**

At most every 2 minutes the app asks `api.anthropic.com/api/oauth/usage` for
your usage, sending the sign-in token; when the token has expired it renews it
at `platform.claude.com/v1/oauth/token`. These are the same Anthropic endpoints
Claude Code uses. The token is sent nowhere else and nothing else is sent.
"Login" and "Logout" open a terminal running Claude Code's own `claude auth`
commands.

**Contact**

Questions: open an issue at
<https://github.com/Arifedisant/ClaudeCodeUsageBarWindows/issues>.

---

## Kebijakan privasi: AI Usage Bar

AI Usage Bar menampilkan pemakaian jatah Claude Code di taskbar Windows.
Aplikasi ini tidak mengumpulkan, mengirim, atau menjual data apa pun.

- **Yang dibaca:** e-mail dan paket akun Claude dari `.claude.json`, token login
  Claude Code dari `.claude\.credentials.json` (hanya untuk menanyakan pemakaian
  ke Anthropic), dan `.claude\usage-state.json` sebagai cadangan.
- **Yang ditulis:** pengaturan aplikasi sendiri; dan hanya bila memilih
  **Sambungkan ke Claude Code**, salinan hook status line di
  `.claude\ai-usage-bar\` serta entri `statusLine` di `.claude\settings.json`
  (status line lama disimpan dan dikembalikan saat diputuskan).
- **Jaringan:** paling sering tiap 2 menit aplikasi menanyakan pemakaian ke
  server Anthropic (`api.anthropic.com`), dan memperbarui token yang kedaluwarsa
  di `platform.claude.com`, sama seperti Claude Code. Token baru disimpan
  kembali ke `.credentials.json`. Token tidak dikirim ke tempat lain.
- **Kontak:** buka issue di tautan GitHub di atas.
