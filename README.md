# Claude Code Skills — Examples

Example skills from Scott Person's March 5, 2026 talk on building a personal AI agent with Claude Code.

## What Are Skills?

A Claude Code skill is a markdown file (`SKILL.md`) that teaches Claude how to perform a specific task. No code required — just structured instructions that Claude follows. Think of it as a runbook that your AI agent can execute.

Skills can:

- Define multi-step workflows (scan a file → process it → file the results)
- Wrap CLI tools (give Claude access to external APIs via command-line scripts)
- Encode domain knowledge (how your organization handles certain tasks)

## What's in This Repo

| Skill | What It Does |
|-------|-------------|
| [notes-inbound](skills/notes-inbound/SKILL.md) | Scan handwritten notes → Claude's vision reads them → entries auto-filed by date into Obsidian |
| [canvas](skills/canvas/SKILL.md) | 112-command CLI for Canvas LMS — assignments, grades, discussions, quizzes, submissions, and more |

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and working
- An [Anthropic API key](https://console.anthropic.com/) or Claude Max subscription
- macOS, Linux, or WSL

### Per-skill requirements

**notes-inbound:**
- An [Obsidian](https://obsidian.md) vault (or any folder of markdown files)
- `pdftoppm` for PDF input (optional — JPG input needs nothing extra)
  ```bash
  brew install poppler    # macOS
  sudo apt install poppler-utils  # Linux
  ```

**canvas:**
- Python 3.x
- `canvasapi` Python package (`pip3 install canvasapi` or `pip3 install -r requirements.txt`)
- A Canvas LMS API token (get it from Canvas → Settings → Approved Integrations → New Access Token)

## Installation

### 1. Clone this repo

```bash
git clone https://github.com/jsperson/claude_code_talk.git
cd claude_code_talk
```

### 2. Copy the skill(s) you want into your project

Claude Code looks for `SKILL.md` files in your project directory. Copy the skill folder into your working directory:

```bash
# Copy notes-inbound into your project
cp -r skills/notes-inbound /path/to/your/project/skills/

# Copy canvas into your project
cp -r skills/canvas /path/to/your/project/skills/
```

Or add this repo as an additional directory when launching Claude Code:

```bash
claude --add-dir /path/to/claude_code_talk
```

### 3. Configure paths

**notes-inbound** — Edit the vault paths at the bottom of `SKILL.md` to point to your Obsidian vault:

```markdown
- **Inbound**: `<your-vault>/Personal Notes/Inbound Notes/`
- **Archive**: `<your-vault>/Personal Notes/zzArchivedPDFs/`
- **Output**: `<your-vault>/Personal Notes/Personal-Notes-YYYY.md`
```

**canvas** — Install the dependency, configure your Canvas URL and API token:

```bash
# Install Python dependency
pip3 install -r requirements.txt

# Configure your Canvas instance URL
mkdir -p ~/.config/canvas
echo "https://your-school.instructure.com" > ~/.config/canvas/url

# Store your API token (Canvas → Settings → Approved Integrations → New Access Token)
echo "YOUR_TOKEN_HERE" > ~/.config/canvas/token
chmod 600 ~/.config/canvas/token

# Verify it works
python3 canvas-cli.py courses
```

## Usage

Once a skill is in your project directory, just ask Claude Code to do the thing. It reads the skill file and knows what to do.

### notes-inbound

1. Scan your handwritten notes to JPG (preferred) or PDF
2. Drop them in your `Inbound Notes/` folder
3. Tell Claude Code:

```
> process my notes
```

Claude reads your handwriting using its built-in vision, detects dates written in the margins (`YYYYMMDD` format), splits entries by date, and files them into your personal notes — reverse chronological, with a link back to the original scan.

### canvas

Ask Claude Code about your courses naturally:

```
> what's due this week?
> show my grades
> post a reply to the discussion in my data science class
> submit my assignment for week 8
```

Claude runs the appropriate `canvas-cli.py` commands, parses the JSON output, and gives you a human-readable answer.

## How It Works Under the Hood

```
You: "process my notes"
  │
  ▼
Claude Code reads SKILL.md
  │
  ▼
Finds the workflow:
  1. Check Inbound Notes/ for new files
  2. Read each image with vision
  3. Detect YYYYMMDD date markers
  4. Split and format entries
  5. Insert into Personal-Notes-YYYY.md
  6. Archive the original
  │
  ▼
Executes each step using its built-in tools
(Read, Write, Bash, Vision)
  │
  ▼
Done — notes are filed, original archived
```

The skill file is the entire integration. No plugins to install, no APIs to configure (beyond the skill's own requirements), no code to write.

## Writing Your Own Skills

A skill is a markdown file with optional YAML frontmatter. At minimum:

```markdown
---
name: my-skill
description: What this skill does — used for matching user intent
---

# My Skill

## Workflow

1. Step one — what to do
2. Step two — what to do next
3. Step three — etc.
```

Tips:
- Be specific about file paths, formats, and expected outputs
- Include example commands if wrapping a CLI tool
- Define error handling ("if X fails, do Y")
- Test by asking Claude Code to run it — iterate on the instructions until it gets it right

## Resources

- [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code)
- [Obsidian](https://obsidian.md)
- [Canvas LMS API](https://canvas.instructure.com/doc/api/)

## License

MIT
