# Reel Hook Lab

Generate and score short-video hooks before you spend time (or AI credits) making the video.

Built for creators making Reels, Shorts and TikToks — especially explainers, history, mythology and AI-tool videos where the first 3 seconds decide everything.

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
