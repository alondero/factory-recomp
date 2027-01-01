"""Factory - An Industrial Devolution: recompiler checks and scripted runs of the real game."""
import os
import subprocess
import unittest

from centris.testing import Harness, M68kRecompilerChecks, pixel_counts

H = Harness(__file__)


class RecompilerTest(M68kRecompilerChecks, unittest.TestCase):
    H = H


class GameTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        H.build()

    def test_create_resfile_accepts_a_new_empty_data_fork(self):
        data = H.fresh_dir("unit-resource-data")
        with open(os.path.join(data, "empty.pref"), "wb"):
            pass
        exe = H.build_unit(os.path.join(H.root, "tests", "unit_resource.c"))
        r = subprocess.run([exe], check=False, capture_output=True, text=True, cwd=H.root)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_window_config_hook_fixes_screen_and_keeps_menu(self):
        exe = H.build_unit(os.path.join(H.root, "tests", "unit_window_config.c"))
        r = subprocess.run([exe], check=False, capture_output=True, text=True, cwd=H.root)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_starts_and_draws(self):
        shot = H.out("smoke.bmp")
        if os.path.exists(shot):
            os.remove(shot)
        r = H.run_game(os.path.join(H.scripts, "smoke.txt"))
        self.assertEqual(r.returncode, 0, r.stderr[-3000:])
        pixels = pixel_counts(shot)
        self.assertGreater(pixels.get(0, 0), 250000, "the splash screen did not replace the desktop")
        self.assertGreater(pixels.get(0xFFFFFF, 0), 500, "the splash screen text is missing")

    def test_begin_game_reaches_the_factory(self):
        shot = H.out("begin-game.bmp")
        if os.path.exists(shot):
            os.remove(shot)
        r = H.run_script("begin-game-script.txt", [
            "wait 1200",
            "menu 100 3",
            "wait 120",
            "key return",
            "wait 300",
            "click 496 365",
            "wait 180",
            "click 315 398",
            "wait 300",
            f"screenshot {shot}",
            "quit",
        ])
        self.assertEqual(r.returncode, 0, r.stderr[-3000:])
        self.assertTrue(os.path.exists(shot), "the game exited before the script completed")
        pixels = pixel_counts(shot)
        self.assertGreater(pixels.get(0x880000, 0), 1000, "the factory's red pipework is missing")
        self.assertGreater(pixels.get(0x0033FF, 0), 1000, "the factory floor's blue machinery is missing")


if __name__ == "__main__":
    unittest.main()
