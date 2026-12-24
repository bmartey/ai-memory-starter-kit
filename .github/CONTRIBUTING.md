# Contributing

Bug reports, ideas and small fixes are welcome.

## Before you share anything

Work in a copy of this kit, not in your own `persistent-memory` folder. Your notes must never be part of an issue or a pull request. The privacy check below helps, but read your changes yourself too.

## Suggest a change

1. For anything larger than a small fix, open an issue first so we can agree on it.
2. Fork the repository and make the change in a new branch.
3. Run both checks:

   ```
   python -m unittest discover tests
   python persistent-memory/tools/privacy_check.py .
   ```

4. Open a pull request that says what changed, why, and how you tested it.

## Keep it simple

- Plain words and short steps.
- Python standard library only, for version 3.10 and newer.
- A new short code should be useful to most people. If it only suits your own setup, keep it in your own copy with `US`.
- Try a new or changed short code in a real chat, and say which AI tool you used.
- Never include real names, passwords, keys or company details, even in examples.
