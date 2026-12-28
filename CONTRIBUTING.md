# Contributing

Thanks for helping improve INFINITE MEMORY.

Before opening a pull request:

1. Explain the memory problem your change addresses.
2. Keep the core skill portable and model-vendor neutral.
3. Never add secrets, personal data, or real user memory dumps to examples or tests.
4. Do not invent storage APIs or claim an integration works without testing it.
5. Include a reproducible example and update documentation for behavior changes.

Run local validation:

```bash
python scripts/validate_skill.py
python -m unittest discover -s tests -v
```

Storage integrations must be optional, documented separately, and based on a real supported interface. The core skill must remain useful without a configured backend and must disclose session-only behavior.

Use a concise pull request title, describe the behavior change, list validation performed, and disclose limitations.
