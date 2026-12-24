# Changelog

## Unreleased

- Security: two libraries in the app window are updated, serde_json to 1.0.157 and url to 2.5.9. They had 4 known problems.

## 0.1.12 (2026-12-24)

- A table pasted from a web page keeps its columns when a cell has `\|` in it. Before, that cell was split in two.

## 0.1.11 (2026-12-24)

- Security: four libraries inside the app are updated, which fixes 5 known problems. opentelemetry-api 1.45.2 stops a crafted message from a connected AI app from slowing the app down. DOMPurify 3.5.2 and es-toolkit 1.54.0 (used to draw diagrams) and cookie 0.18.4 (used by the app window) fix problems in parts the app does not use.

## 0.1.10 (2026-12-23)

- Security: pypdf, the library that reads the PDFs in your memory for your AI, is updated to 7.2.0. It fixes 8 known problems where a crafted PDF could freeze the app or use very much memory.

## 0.1.9 (2026-12-22)

- Search understands time words in a question, like "last week", "last 10 days" or "in September": notes from that time come higher. It never hides other notes. English only.

## 0.1.8 (2026-11-24)

- A big Encrypted memory opens much faster. On a memory with about 4,000 folders and 22,000 files, unlock to first search went from about 7.8 s to about 4.3 s, unlock from 1.8 s to about 0.9 s, and the first search from about 1 s to 35 ms. Search results are the same.
- Your AI's `status` tool says how many broken entries an Encrypted memory skipped, so you know to run Cryptomator's Health check.

## 0.1.7 (2026-11-23)

- An Encrypted memory with a broken entry inside, like an empty folder left by a sync, opens again. Before, it showed nothing at all. The app now skips what is broken and opens the rest, like Cryptomator does.
- A new logo: the Phygital Brain brain, in Memory's lime and blue. The app icon is the brain on a night tile.
- Search hides more kinds of secrets: keys in JSON like `"api_key": "..."`, `X-API-Key` headers and PGP private key blocks. They show as `[REDACTED]` the next time a memory is opened.

## 0.1.6 (2026-10-31)

- A big memory opens much faster. Your notes show right away and search gets ready behind them, a few seconds later. On a memory of 6,000 notes, the notes now show in under 3 seconds instead of about 8.
- Right-click a note or a folder for **Copy path**: the path in the memory, the `[[link]]` (notes only), or the full path on your computer. The full path is there for an Open memory, and for an Encrypted one while it's shown in Finder. Clicking a note's path at the top now offers the full path for an Open memory too.

## 0.1.5 (2026-10-29)

- `search_notes` takes an optional `inside`, like `Projects`: only notes in that subfolder come back.
- `status` shows a folder map that makes itself: each main folder, its note count, and the first line of its `README.md`, `AGENTS.md` or `CLAUDE.md` (or its recent notes). Private folders are counted, never described.

## 0.1.4 (2026-10-29)

- **Check for updates** in the Phygital Memory menu: it looks right away, and installs a new version or says you have the latest.
- Coloured labels written as `<span style="...">` (like the badges Obsidian shows) are drawn as labels. Click into one to edit its code.
- An AI agent connected to the app waits for it while it restarts, for an update say, instead of failing.

## 0.1.3 (2026-10-29)

- Home shows the two latest daily notes side by side, not only the newest.
- The Claude Code command the app shows, and its **Add to Claude Code for me** button, put the server's name first. Before, Claude Code read the name as part of the key setting and refused the command.

## 0.1.2 (2026-10-29)

- A tidier start screen: the three tags on one line, smaller New memory and Open memory buttons, and the language picker the same width.

## 0.1.1 (2026-10-29)

- AI agents can start Phygital Memory themselves. With the app closed, they reach your Open memories (search, read and, with Allow edits, write). With the app open, they go through it as before. The setup the app shows uses this when it can. See [docs/connect-your-ai.md](docs/connect-your-ai.md#two-ways-in).
- A new memory marks **Open** as Recommended, and a new guide, [Find your threat model](docs/find-your-threat-model.md), says who needs Encrypted.
- The start screen grows with the window, says what the app is (notes app, open source, encrypted when you want), and has two clear buttons: **New memory** and **Open memory**, with a tidier language picker.
- **AI › Connect an AI app**: its own window, like Link a computer, with a tab for AI agents on this computer and one for the web and phones, which shows the four ways in. A new guide, [Use it from your phone](docs/phone.md), has the steps.
- A new update key. Version 0.1.0 can't install the next version by itself: download it once from the Releases page, and updates are automatic again after that.
- A removed memory stays removed. Before, the default `~/Phygital Memory` came back on every start while its folder was still on disk.
- Removing a memory now also stops its GitHub and S3 backups. Before, its last backup kept uploading until the app restarted, and git's files for it stayed behind.
- Clearer descriptions for the AI tools: when to use each one, whether it only reads or needs Allow edits, and what comes back.
- Windows retested by hand with 0.1.0: Show in folder, the folder picker and the close button all work now. The docs no longer list them as known issues.

## 0.1.0 (2026-10-29)

- First version of Phygital Memory, for Mac, Windows and Linux. It keeps your notes as a memory your AI can use, in one of two kinds: **Open** (a plain folder any AI app can read, no password) or **Encrypted** (a Cryptomator format 8 vault, opened with your password, or Touch ID on a Mac).
- The app has an editor, search, version history for every note, a trash that keeps things for 7 days, a note graph, and a Finder view of an unlocked memory (Mac only for now).
- AI apps reach your memories through one local door (an MCP server on your own computer). Each app gets its own key, can be read only or allowed to edit, and sees only the memories you pick. Every AI change can be undone. 17 tools: search, read, write, move, trash, and your AI tasks.
- AI tasks: a hidden note in each memory (`.ai-tasks/AI tasks.md`, To do and Done) where you hand work to your AI. It is never shared.
- Backups to a private GitHub repo, a WebDAV server, Amazon S3 or Cloudflare R2, or one backup file. Encrypted memories are backed up as encrypted files.
- Sharing from computer to computer with no account and no cloud, through Syncthing: a whole memory, one folder or one file, with Can edit or Can view. Both computers must be online with the app open at the same time. Link your own second computer the same way.
- Make it a Phygital Brain: one setup page builds the folders, rules and first notes, connects an AI app, and leaves one AI task to finish the rest.
- The screens come in 41 languages. The translations were made with AI and checked by a script. Native speakers have not read them yet.
- Runs on Mac (one universal download for Apple and Intel), Windows (x64, and Windows on ARM through emulation) and Linux (x64 and ARM: `.deb`, `.rpm` and AppImage). Windows is built but not fully tested yet. The Mac and Windows downloads are not code-signed.
- Phygital Memory Server: the same app on your own server, with a passphrase login, and the AI door at your own https address, so AI apps on the web and on phones can connect, and a Docker image built with each release. It keeps in step with your computer through Link my computer or the same WebDAV storage. See [docs/server.md](docs/server.md).
- Updates itself from the latest GitHub Release. Updates are signed with the project's update key, so only real releases install.
- License: AGPL-3.0-only.
