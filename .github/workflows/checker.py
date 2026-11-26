name: Check padel spaces

on:
  schedule:
    - cron: "*/5 * * * *"
  workflow_dispatch:
    inputs:
      test:
        description: "Send a test alert only"
        type: boolean
        default: false

permissions:
  contents: write

concurrency:
  group: padel-check
  cancel-in-progress: false

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install tools
        run: pip install requests beautifulsoup4

      - name: Run checker
        run: python checker.py
        env:
          NTFY_TOPIC: ${{ secrets.NTFY_TOPIC }}
          TEST_ONLY: ${{ inputs.test }}

      - name: Save state
        run: |
          git config user.name "padel-checker"
          git config user.email "padel-checker@users.noreply.github.com"
          git add state.json
          git diff --cached --quiet || (git commit -m "Update state" && git push)
