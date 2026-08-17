# VocalCare Voice Load Monitor

## VocalCare

Estimates vocal-load risk from synthetic session features and recommends recovery breaks for singers, teachers, and voice performers.

```mermaid
flowchart LR
A[Music representation] --> M[ML or analytical engine] --> R[Explainable music output]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

Creates `artifacts/voice_load_report.csv`. Included data is synthetic or text-only. Use only audio and lyrics for which you have permission. This is an educational music-technology prototype, not medical, psychological, copyright, or professional mastering advice.

## License

MIT
