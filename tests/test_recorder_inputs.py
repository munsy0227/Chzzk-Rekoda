"""Recorder JSON compatibility and private Streamlink authentication."""

import asyncio
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, Mock, patch

import chzzk_record as recorder


class RecorderInputs(unittest.IsolatedAsyncioTestCase):
    async def test_config_roundtrip_and_last_good_value(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.json"
            with patch.object(recorder, "CONFIG_FILE_PATH", path), \
                    patch.object(recorder, "logger", Mock()):
                for name in ("한글", "日本語", "臺灣", "a\\b", "🎥"):
                    config = {"channels": [{"name": name}], "record_previous_hour": True}
                    for ascii_only in (True, False):
                        path.write_text(json.dumps(config, ensure_ascii=ascii_only), encoding="utf-8")
                        self.assertEqual(recorder.load_config_sync(), config)
                        self.assertEqual(await recorder.load_config_async(), config)
                for invalid in (b"{", b"NaN", b"Infinity", b"1e400", b'"\\ud800"', b'"\xff"'):
                    path.write_bytes(b'{"bad":' + invalid + b'}')
                    self.assertEqual(recorder.load_config_sync(), {})
                    self.assertEqual(await recorder.load_config_async(), config)

    async def test_cookie_values_are_removed_from_streamlink_logs(self):
        stream = asyncio.StreamReader()
        stream.feed_data(b"Cookie: NID_AUT=dummy-one; NID_SES=dummy-two\n")
        stream.feed_data(b"failure {'NID_SES': 'dummy-two'}\n")
        stream.feed_eof()
        with patch.object(recorder, "logger") as logger:
            await recorder.read_log_stream(stream, "streamlink", "example")
        self.assertEqual(logger.info.call_count, 2)
        self.assertNotIn("dummy-", repr(logger.info.call_args_list))

    async def test_quality_response_preserves_order_and_limits(self):
        names = ["720p60", "1080p60_alt", "144p", "best"]
        payload = json.dumps({"streams": dict.fromkeys(names)}).encode()
        limit = 2 * 1024 * 1024
        for data in (payload.ljust(limit), payload.ljust(limit + 1), b'{"streams":[]}',
                     b"[" * 3000 + b"]" * 3000, b'{"streams": {"best": NaN}}'):
            process = Mock(returncode=0, wait=AsyncMock())
            process.stdout.read = AsyncMock(side_effect=[data, b""])
            with patch.object(recorder, "start_streamlink_process", return_value=process):
                lookup = recorder.discover_stream_qualities("test", {}, "ffmpeg")
                if len(data) == limit:
                    self.assertEqual(await lookup, names)
                else:
                    with self.assertRaises(ValueError):
                        await lookup

    async def test_streamlink_cookie_pipe_and_request_scope(self):
        # Inspect requests prepared in the child without sending them.
        probe = """
import sys
from http.cookies import SimpleCookie
from streamlink import Streamlink
from plugin.chzzk import Chzzk
session = Streamlink({"no-plugin-cache": True})
Chzzk(session, "https://chzzk.naver.com/live/test",
      {"auth-stdin": "--chzzk-auth-stdin" in sys.argv})
for url in ("https://api.chzzk.naver.com/service/v3/channels/test/live-detail",
            "https://cdn.example.com/a.ts", "http://api.chzzk.naver.com/service/",
            "https://api.chzzk.naver.com/other/"):
    header = session.http.prepare_new_request(url=url).headers.get("Cookie", "")
    print(",".join(sorted(SimpleCookie(header))))
"""
        auth = {"NID_AUT": "synthetic-private-a", "NID_SES": "synthetic-private-b"}
        for flag in ("--json", "--stdout"):
            for cookies in ({}, {"NID_AUT": auth["NID_AUT"]}, auth):
                with patch.object(recorder, "get_dns_settings_sync", return_value={"enable": False}), \
                        patch.object(recorder, "create_isolated_subprocess_exec",
                                     wraps=recorder.create_isolated_subprocess_exec) as launch:
                    process = await recorder.start_streamlink_process(
                        [sys.executable, "-c", probe, flag], cookies, stderr=asyncio.subprocess.PIPE
                    )
                    output, errors = await asyncio.wait_for(process.communicate(), 15)
                    self.assertEqual(process.returncode, 0, errors)
                    for value in auth.values():
                        self.assertFalse(value in repr(launch.call_args))
                        self.assertNotIn(value.encode(), errors + output)
                    self.assertEqual(output.splitlines(), [
                        b"NID_AUT,NID_SES" if cookies == auth else b"", b"", b"", b"",
                    ])
