"""Optional fragment validation must retain the recorder's error contract."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import hls_continuity as hls
import native_backend as backend


class NativeMediaTests(unittest.TestCase):
    def test_missing_disabled_broken_or_incompatible_extension(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(
            backend, "NATIVE_DIR", Path(directory)
        ):
            root = Path(directory)
            self.assertIsNone(backend.native_media_validator())
            binary = root / "bin" / ("rust_media_validator" + backend.EXTENSION_SUFFIXES[0])
            binary.parent.mkdir()
            binary.touch()
            self.assertIsNone(backend.native_media_validator())
            with patch("importlib.util.module_from_spec") as load:
                (root / ".disabled").touch()
                self.assertIsNone(backend.native_media_validator())
                load.assert_not_called()
                (root / ".disabled").unlink()
                load.return_value.API_VERSION = 2
                with patch("importlib.machinery.ExtensionFileLoader.exec_module"):
                    self.assertIsNone(backend.native_media_validator())
                load.assert_called_once()

    def test_invalid_media_is_not_retried_in_python(self):
        validator = Mock(side_effect=ValueError("Incomplete transport stream"))
        with patch.object(hls, "_rust_validate_media", validator), patch.object(
            hls, "_validate_media_python"
        ) as fallback:
            with self.assertRaisesRegex(hls.Unavailable, "Incomplete transport stream") as error:
                hls.validate_media(b"G")
            self.assertEqual(error.exception.category, "invalid_media")
            self.assertIs(hls._rust_validate_media, validator)
            fallback.assert_not_called()

    def test_incompatible_call_disables_rust_and_rechecks_current_input(self):
        for validator in (Mock(side_effect=TypeError), Mock(return_value=False)):
            with self.subTest(validator=validator), patch.object(
                hls, "_rust_validate_media", validator
            ):
                with self.assertRaisesRegex(hls.Unavailable, "Incomplete MP4 box header"):
                    hls.validate_media(b"G", is_map=True)
                hls.validate_media(b"G" * 188)
                validator.assert_called_once_with(b"G", True)
                self.assertIsNone(hls._rust_validate_media)

    @unittest.skipUnless(hls._rust_validate_media, "Optional media extension not installed")
    def test_real_extension_handles_media_and_init_without_python(self):
        with patch.object(hls, "_validate_media_python") as fallback:
            hls.validate_media(b"G" + bytes(187))
            hls.validate_media(bytes(4) + b"moov", is_map=True)
            hls.validate_media(b"\0\0\0\x08moof" + bytes(4) + b"mdat")
            with self.assertRaisesRegex(hls.Unavailable, "Unexpected media container"):
                hls.validate_media(bytes(4) + b"moov")
            fallback.assert_not_called()
