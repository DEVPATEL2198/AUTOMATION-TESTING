import io
import plistlib
import zipfile

import pytest

from app.services.build_service import BuildValidationError, inspect_build


def _zip_bytes(entries: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, content in entries.items():
            archive.writestr(name, content)
    return buffer.getvalue()


def test_valid_apk_passes_structural_checks():
    payload = _zip_bytes(
        {
            "AndroidManifest.xml": b'<manifest><uses-permission android:name="android.permission.INTERNET"/></manifest>',
            "META-INF/CERT.RSA": b"signed",
            "classes.dex": b"dex",
        }
    )

    inspection = inspect_build("sample.apk", payload)

    assert inspection.platform == "android"
    assert inspection.signature_status == "verified"
    assert "android.permission.INTERNET" in inspection.permissions


def test_apk_missing_signature_is_rejected():
    payload = _zip_bytes({"AndroidManifest.xml": b"<manifest />"})

    with pytest.raises(BuildValidationError, match="signature"):
        inspect_build("unsigned.apk", payload)


def test_malware_gate_rejects_eicar_marker():
    payload = _zip_bytes(
        {
            "AndroidManifest.xml": b"<manifest />",
            "META-INF/CERT.RSA": b"signed",
            "assets/eicar.txt": b"EICAR-STANDARD-ANTIVIRUS-TEST-FILE",
        }
    )

    with pytest.raises(BuildValidationError, match="Malware"):
        inspect_build("infected.apk", payload)


def test_valid_ipa_extracts_bundle_metadata():
    plist_payload = plistlib.dumps(
        {
            "CFBundleIdentifier": "com.example.ios",
            "CFBundleShortVersionString": "1.2.3",
            "CFBundleVersion": "45",
        }
    )
    payload = _zip_bytes(
        {
            "Payload/Example.app/Info.plist": plist_payload,
            "Payload/Example.app/_CodeSignature/CodeResources": b"signed",
        }
    )

    inspection = inspect_build("sample.ipa", payload)

    assert inspection.platform == "ios"
    assert inspection.package_name == "com.example.ios"
    assert inspection.version_name == "1.2.3"
    assert inspection.version_code == "45"
