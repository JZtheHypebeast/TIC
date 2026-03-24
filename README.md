# TIC
The Threat Intelligence collector rebuilt.

## Run
```bash
python3 app/main.py
```

## Source Profiles
- Default profile comes from `config/default.yaml` -> `profiles.default`.
- Override active profile per run with `TIC_PROFILE`.

Examples:
```bash
TIC_PROFILE=healthcare python3 app/main.py
TIC_PROFILE=full python3 app/main.py
TIC_PROFILE=financial_institution python3 app/main.py
```

Available profiles live in `config/profiles/`.
