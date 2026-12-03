# Local dashboard certificates

Certificate and private-key files are deliberately not stored in Git.

Generate a self-signed development certificate pair from the repository root:

```powershell
python scripts/generate_dev_cert.py
```

This creates:
- `config/certs/jarvis.crt` and `config/certs/jarvis.key`
- `config/certs/ultron.crt` and `config/certs/ultron.key`

The key files are ignored by Git. Self-signed certificates trigger browser trust warnings and are for local development only. Do not reuse these keys in production or share them.
