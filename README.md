# duroey

[Website](https://duroey.github.io/) · [中文主页](https://duroey.github.io/zh/) · [GitHub profile](https://github.com/duroey)

I build tools for people who think out loud. These are notes on voice interaction, personal agents, and how to find someone to build with.

- [MyType](https://duroey.github.io/mytype/) — [A macOS voice workspace](https://github.com/duroey/MyType) for dictation, task handoff, and finding Codex, Claude Code, and Antigravity sessions.
- [DSH Study Tree](https://duroey.github.io/dsh-study-tree/) — [A DeepSeek Harness plugin](https://github.com/duroey/dsh-study-tree) for following a side question and returning to the original conversation.
- [Who should my personal agent introduce me to?](https://duroey.github.io/collaboration/) — How can an agent tell whether I want to keep doing something or hand it off?

## Editing the site

GitHub Pages serves the `docs/` directory of `main`. The pages are static. The English and Chinese text lives in `build.py`. Styles, the profile picture, fonts, and the link preview live under `docs/assets/`.

Run these commands from the repository root with Python 3 to regenerate and check the pages, then preview them locally.

```sh
python3 build.py
python3 check.py
python3 -m http.server 8715 --bind 127.0.0.1 --directory docs
```

Commit the edited source and generated pages together. To regenerate the link preview after updating the portrait, run `node social.cjs | rsvg-convert -o docs/assets/cover.png` with Node.js and librsvg installed. The rendered image is already included.

The bundled fonts are [DM Sans](docs/assets/FONT-LICENSE.txt) and [Source Serif 4](docs/assets/SOURCE-SERIF-LICENSE.txt), both under the SIL Open Font License.
