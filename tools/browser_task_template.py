#!/usr/bin/env python3
"""Added by rqstudio.

Print a ready-to-edit Browser Use task template and check the
local Python version. It does not open a browser or call any model.

Usage:
    python tools/browser_task_template.py "your task" example.com
"""

import sys

TEMPLATE = '''from browser_use import Agent, Browser, ChatOpenAI

agent = Agent(
    {task!r},
    llm=ChatOpenAI("your-model-name"),
    browser=Browser("chromium"),
    allowed_domains=[{domain!r}],
)
print(agent.run_sync().final_result())
'''


def main() -> int:
    task = sys.argv[1] if len(sys.argv) > 1 else "Describe the task here"
    domain = sys.argv[2] if len(sys.argv) > 2 else "example.com"

    version = sys.version_info
    print(f"Python: {version.major}.{version.minor}.{version.micro}")
    if version < (3, 11):
        print("Browser Use needs Python 3.11 or newer.")
    try:
        import browser_use  # noqa: F401
        print("browser_use package: installed")
    except ImportError:
        print("browser_use package: not installed "
              "(pip install 'browser-use==1.0.12')")

    print("\nTask template (edit the model name before running):\n")
    print(TEMPLATE.format(task=task, domain=domain))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
