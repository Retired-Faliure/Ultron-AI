"""Generate local-only self-signed TLS certificates for the ULTRON dashboard.

Requires the 'cryptography' package. Never commit the generated private keys.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID


ROOT = Path(__file__).resolve().parents[1]
CERT_DIR = ROOT / "config" / "certs"


def main() -> None:
    CERT_DIR.mkdir(parents=True, exist_ok=True)
    key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COMMON_NAME, "ULTRON Local Dashboard"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "ULTRON Development"),
    ])
    now = datetime.now(timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=180))
        .add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName("localhost"),
                x509.IPAddress(__import__("ipaddress").ip_address("127.0.0.1")),
                x509.IPAddress(__import__("ipaddress").ip_address("::1")),
            ]),
            critical=False,
        )
        .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
        .sign(key, hashes.SHA256())
    )
    key_bytes = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    cert_bytes = cert.public_bytes(serialization.Encoding.PEM)
    for stem in ("jarvis", "ultron"):
        (CERT_DIR / f"{stem}.key").write_bytes(key_bytes)
        (CERT_DIR / f"{stem}.crt").write_bytes(cert_bytes)
    print(f"Development certificates written to {CERT_DIR}")
    print("Private keys are local-only. Do not commit or distribute them.")


if __name__ == "__main__":
    main()
