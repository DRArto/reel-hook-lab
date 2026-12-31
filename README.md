# Reel Hook Lab

Generate and score short-video hooks before you spend time (or AI credits) making the video.

Built for creators making Reels, Shorts and TikToks — especially explainers, history, mythology and AI-tool videos where the first 3 seconds decide everything.

## How to use (step by step)

No install and no dependencies — you only need Python 3.9+.

1. Clone the repo and enter it:
   ```bash
   git clone https://github.com/DRArto/reel-hook-lab.git
   cd reel-hook-lab
   ```
2. Check Python is available: `python3 --version` (3.9 or newer).
3. Generate hooks for your topic:
   ```bash
   python3 hook_lab.py "what ancient humans did all day" --audience beginners --count 3
   ```
4. Read the ranked output — higher score first:
   ```text
   1. [81] You do this every day. But what about what ancient humans did all day?
   2. [75] You have 30 seconds. Here is what ancient humans did all day, simply.
   3. [73] 3 things about what ancient humans did all day nobody told beginners.
   ```
5. Or score a hook you already wrote:
   ```bash
   python3 hook_lab.py --score "You scroll for 7 hours. Ancient humans had no phone. So what filled their day?"
   ```
   Output: `Score: 83/100` plus the reasons (length, number, question, second person).

### Options
- `--audience WORD` — who it is for, e.g. `beginners`, `students`.
- `--count N` — how many hooks (default up to 8).
- `--language en|hinglish` — English or Roman-Hindi templates.
- `--score "HOOK"` — score one hook instead of generating.
- `--json` / `--csv` — machine-readable output; `--csv > hooks.csv` for a spreadsheet.
- `--history FILE.jsonl` — record used hooks and skip repeats for the same topic.
- `python3 hook_lab.py --help` — full help. Tests: `python3 -m unittest discover -s tests -v`.

## Quick start
No dependencies. Python 3.9+.

```bash
python3 hook_lab.py "what ancient humans did all day" --audience beginners --count 8
python3 hook_lab.py --score "You scroll for 7 hours. Ancient humans had no phone. So what filled their day?"
python3 hook_lab.py --score "You scroll 7 hours. But what did ancient humans do?" --json  # machine-readable score + reasons
python3 hook_lab.py "ancient humans" --audience students --language hinglish --count 5
python3 hook_lab.py "ancient humans" --count 8 --csv > hooks.csv  # spreadsheet-ready score,hook rows
python3 hook_lab.py "ancient humans" --count 3 --history hooks-history.jsonl  # skip previously used hooks for this topic
```

## What it does
- Generates hooks from proven structures: modern-life flip, myth-bust, number, mistake, versus, what-if, hidden-detail and timeline.
- Five Hinglish (Roman Hindi) templates with `--language hinglish`, for creators whose audience speaks that way.
- Scores any hook 0-100 for length, curiosity, specificity, numbers/questions and second-person address.
- Explains *why* a hook scored that way, so you learn the pattern instead of copying templates blindly.
- `--csv` exports ranked hooks (or a scored hook with its reasons) for A/B testing in a spreadsheet; commas in topics are quoted correctly.

## Example output
```text
1. [91] You scroll for 7 hours a day. But what did ancient humans do all day?
2. [84] The biggest myth about what ancient humans did all day is wrong.
```

## Who this helps
New creators who have a good topic but a weak opening line, and anyone A/B testing hooks before generating video.

## Roadmap
- Hook history file so you do not repeat yourself

Contributions welcome — see CONTRIBUTING.md. MIT licensed.
