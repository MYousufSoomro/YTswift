<p align="center">
  <img src="assets/logo.png" alt="YTswift" width="120">
</p>

<h1 align="center">YTswift</h1>

<p align="center">
  A fast, native, ad-free YouTube desktop client for Windows and Linux, written in Rust.<br>
  No browser, no ads, no tracking — with SponsorBlock, DeArrow, and Return YouTube Dislike built in.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-0078D6" alt="Windows and Linux">
  <img src="https://img.shields.io/github/v/release/MYousufSoomro/YTswift?include_prereleases&sort=semver&label=release" alt="Latest release">
  <a href="https://github.com/MYousufSoomro/YTswift/releases"><img src="https://img.shields.io/github/downloads/MYousufSoomro/YTswift/total?label=downloads&color=FF0033&cacheSeconds=3600" alt="Total downloads"></a>
  <img src="https://img.shields.io/badge/built%20with-Rust-B7410E" alt="Rust">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license">
</p>

<p align="center">
  <img src="docs/screenshots/home.png" alt="YTswift Home feed" width="900">
</p>

## Why YTswift

YTswift delivers a lightweight, distraction-free YouTube experience directly on your desktop without Electron overhead or browser tabs. The UI is GPU-accelerated with [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), and media playback is powered by `libmpv` — so it launches fast, scrolls smoothly, and plays streams directly without loading YouTube's ad pipeline.

## Highlights

**Zero Ads & Less Noise**
- Direct stream playback: no pre-roll, mid-roll, or overlay ads, and no promoted/sponsored cards in feeds or search
- **SponsorBlock** built in with per-category controls (auto-skip, prompt, mark on seek bar, or ignore) and private user ID stats
- **DeArrow** crowdsourced non-clickbait titles and thumbnails
- **Return YouTube Dislike** counts
- Distraction-free toggles to hide Shorts, live streams, premieres, watched videos, comments, related videos, descriptions, chapters, avatars, or view counts
- Channel and keyword blocklists across every feed

**Rich Native Playback**
- `libmpv` playback with hardware decoding, viewport-aware render scaling, opening HLS segment prefetch, codec preference (AV1, VP9, H.264), up to 4K, enhanced bitrate, frame-by-frame stepping (`,` / `.`), and speed controls (per-channel memory + hold Space/mouse for 2×)
- Picture-in-Picture (in-app miniplayer or always-on-top floating window), Theater mode, Fullscreen, and ultrawide auto-crop (`Z` to cycle)
- Multi-tab browsing (`Ctrl+click` or middle-click) with optional independent multi-tab playback (up to 3 simultaneous players)
- Music mode with bottom playback bar, Now Playing queue, and built-in **sleep timer** (timed countdown or end-of-video pause in both Video and Music mode)
- Live streams with live chat, chapters panel, **interactive searchable transcript panel** (live playback sync, language switcher, click-to-seek), Most Replayed heatmap + Jump Ahead, ambient glow, and restored archived annotations
- Styled captions with live preview, storyboard seek-bar previews, "Stats for nerds" (`Shift+I`), and a player right-click menu with playback troubleshooting, debug info, and embed code copy
- Background play, Windows media controls / Linux MPRIS integration, minimize-to-tray on Windows, LAN Cast from phone, and "Open in external player" (VLC / mpv)

**Privacy & Ownership**
- Works completely without an account: local SQLite storage for subscriptions, watch history, watch later, favorites, and custom playlists, plus an account-free "For you" recommendation engine
- Optional Google sign-in via YouTube TV device activation (`youtube.com/activate`) for your own Home feed, subscriptions (isolated cleanly per account when switching accounts), playlists, and watch history sync
- Import from YouTube Takeout, NewPipe, FreeTube, or OPML; export to NewPipe JSON, YouTube CSV, OPML, or full backup JSON

**Downloads & Browser Integration**
- Download video or audio in any quality via `yt-dlp` and `FFmpeg` (both can be fetched in-app from *Settings → Downloads*), or export transcripts (`.txt` / `.srt`)
- Companion [userscript](userscript/ytswift.user.js) for Tampermonkey/Violentmonkey adds an *Open in YTswift* button (`Alt+S`) on youtube.com using the `ytswift://` protocol

## Screenshots

<table>
  <tr>
    <td><img src="docs/screenshots/live.png" alt="Live stream with live chat"></td>
    <td><img src="docs/screenshots/search.png" alt="Search results"></td>
  </tr>
  <tr>
    <td align="center">Live streams with chat</td>
    <td align="center">Search</td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/settings.png" alt="General settings"></td>
    <td><img src="docs/screenshots/sponsorblock.png" alt="SponsorBlock settings"></td>
  </tr>
  <tr>
    <td align="center">Settings</td>
    <td align="center">SponsorBlock and DeArrow</td>
  </tr>
  <tr>
    <td colspan="2" align="center"><img src="docs/screenshots/stats.png" alt="Stats for nerds" width="60%"><br>Stats for nerds</td>
  </tr>
</table>

## Install

Grab the latest build from the [Releases page](https://github.com/MYousufSoomro/YTswift/releases).

### Windows 10/11 (64-bit)
- **Installer (recommended)**: Download and run `YTswift-<version>-setup.exe`. Installs per-user (no admin prompt required), registers `ytswift://` links, and supports seamless in-app self-updates (*Settings → About*).
- **Portable**: Download `YTswift-<version>-windows-x64.zip`, extract all files, and launch `ytswift.exe` (keep `libmpv-2.dll` and `vulkan/` beside it).

### Linux (x86_64)
- **Debian / Ubuntu / Mint**: `sudo apt install ./ytswift_<version>_amd64.deb`
- **Fedora / openSUSE**: `sudo dnf install ./ytswift-<version>.x86_64.rpm`
- **AppImage**: Make `YTswift-<version>-x86_64.AppImage` executable (`chmod +x`) and run it (`libmpv` is bundled inside).
- **Tarball**: Extract `YTswift-<version>-linux-x86_64.tar.gz` and run `./install.sh` (requires `libmpv` from your distro package manager).

## Building from Source

You need:
- **Rust 1.85+** (2024 edition) via [rustup.rs](https://rustup.rs)
- **libmpv** on Windows: download `mpv-dev-x86_64` from [shinchiro's mpv builds](https://github.com/shinchiro/mpv-winbuild-cmake/releases) and place `libmpv-2.dll` in `third_party/mpv/`
- **yt-dlp** and **FFmpeg** (optional, recommended for >360p downloads and fallback extraction)

```powershell
git clone https://github.com/MYousufSoomro/YTswift.git
cd YTswift
cargo build --release
```

The binary is output to `target\release\ytswift.exe`. To build the Windows installer with [Inno Setup 6](https://jrsoftware.org/isinfo.php):

```powershell
ISCC.exe /DAppVersion=1.0.0 installer\ytswift.iss
```

## Data Location

Settings (`settings.json`) and local SQLite data (`ytswift.db`) are stored in:
- **Windows**: `%APPDATA%\YTswift\`
- **Linux**: `~/.local/share/YTswift/`

Override with the `YTSWIFT_DATA_DIR` environment variable for portable profiles.

## Credits & Acknowledgements

YTswift is built upon the open-source **[Stream Tube](https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop)** desktop project created by **[Avaneesh Inamdar](https://github.com/Avaneesh-Inamdar)** (MIT License).

Additional open-source projects & services powering YTswift:
- [GPUI](https://github.com/zed-industries/zed) & `gpui-kit`
- [mpv / libmpv](https://mpv.io/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) & [yt-dlp/ejs](https://github.com/yt-dlp/ejs)
- [SponsorBlock](https://sponsor.ajay.app/), [DeArrow](https://dearrow.ajay.app/), and [Return YouTube Dislike](https://returnyoutubedislike.com/)

## License

Licensed under the [MIT License](LICENSE).
