"""The build script maps each fork of the original's Mac files into host files and sidecars."""
import unittest
from unittest import mock

from centris.formats import archive

import extract as game_extract


class ExtractTest(unittest.TestCase):
    def test_forks_and_finder_info_go_into_sidecars(self):
        app = archive.MacFile("Factory 1.3:Factory 1.3", b"", b"app-rsrc")
        graphics = archive.MacFile("Factory 1.3:Data:256 Color Graphics", b"", b"graphics-rsrc",
                                   b"APPL", b"Fcty")
        notes = archive.MacFile("Factory 1.3:Read Me", b"text", b"text-rsrc", b"TEXT", b"ttxt")
        docs = archive.MacFile("Factory 1.3:Documentation:Read Me", b"notes", b"docs-rsrc")
        with mock.patch.object(archive, "unpack", return_value=[app, graphics, notes, docs]), \
                mock.patch.object(archive, "find_app", return_value=app):
            out = game_extract.extract("game.sit")

        self.assertEqual(out["rsrc"], b"app-rsrc")
        self.assertEqual(out["files"], {
            "Data/256 Color Graphics": b"",
            "Data/.256 Color Graphics.rsrc": b"graphics-rsrc",
            "Data/.256 Color Graphics.macfinder": b"APPLFcty" + bytes(24),
            "Read Me": b"text",
            ".Read Me.rsrc": b"text-rsrc",
            ".Read Me.macfinder": b"TEXTttxt" + bytes(24),
        })


if __name__ == "__main__":
    unittest.main()
