# Python Scripts Collection

A collection of small Python scripts for automation and everyday utilities.

> **Need a specific script?**
> [Request it here](https://github.com/UsamaSarwar/scripts/issues/new?template=script_request.md)
> and I'll do my best to build it.

## Available Scripts

| Script                                                  | Description                                                                 | Status    |
| ------------------------------------------------------- | --------------------------------------------------------------------------- | --------- |
| [komarev-view-counter](./scripts/komarev-view-counter/) | GitHub profile view counter automation using the Komarev service            | Active    |
| [tiktok-metadata](./scripts/tiktok-metadata/)           | Extracts TikTok video metadata (views, likes, comments, author, music) to JSON | Active |

Each script folder has its own README with setup and usage details.

## Quick Start

1. **Clone the repository**

   ```bash
   git clone https://github.com/UsamaSarwar/scripts.git
   cd scripts
   ```

2. **Install dependencies** (one time)

   ```bash
   python3 scripts/setup_requirements.py
   ```

3. **Run a script**

   ```bash
   # GitHub profile view counter
   cd scripts/komarev-view-counter
   python3 komarev_view_count_increase.py

   # TikTok metadata for one video, saved as JSON
   cd scripts/tiktok-metadata
   python3 cli.py https://www.tiktok.com/@username/video/1234567890 --json
   ```

## Repository Structure

```
scripts/
├── README.md
├── CONTRIBUTING.md
├── LICENSE                      # MIT
├── requirements.txt             # Shared dependencies (legacy)
├── scripts/
│   ├── setup_requirements.py    # One-time dependency installer
│   ├── komarev-view-counter/
│   └── tiktok-metadata/
├── .templates/                  # Script and README templates for new scripts
├── _layouts/, assets/, index.md # GitHub Pages site
└── .github/                     # Issue templates and Pages workflow
```

## Adding a Script

1. Create a kebab-case folder inside `scripts/` (start from `.templates/`).
2. Add the script and a README explaining what it does and how to run it.
3. Add any new dependencies to `scripts/setup_requirements.py`.
4. Add a row to the table above.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guidelines.

## Security

- Never commit API keys, passwords or other secrets.
- Read configuration from environment variables.
- Test scripts before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).

---

Made by [Usama Sarwar](https://github.com/UsamaSarwar). If these scripts help you, a star on the repository is appreciated.
