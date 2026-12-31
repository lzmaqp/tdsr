import unittest
from io import StringIO
from unittest.mock import patch

import pyte

from tdsr import tdsr


class HistoryLifecycleTest(unittest.TestCase):
	def setUp(self):
		self.state = tdsr.State()
		self.spoken = []
		ctx = patch.multiple(tdsr, state=self.state, screen=None, say=self.spoken.append,
			speech_buffer=StringIO(), create=True)
		ctx.start()
		self.addCleanup(ctx.stop)
		self.screen = tdsr.screen = tdsr.MyScreen(10, 4)
		self.stream = pyte.Stream(self.screen)
		self.stream.feed('a\r\nb\r\nc\r\nd\r\ne')
		tdsr.topOfHistory()

	def test_clear_and_read(self):
		self.state.copy_x, self.state.copy_y = 0, -1
		self.stream.feed('\x1b[3J')
		tdsr.sayline(self.state.revy)
		self.assertEqual(self.spoken[-1], 'b')
		self.assertEqual(self.state.revy, 0)
		self.assertIsNone(self.state.copy_x)

	def test_reset_and_read(self):
		self.stream.feed('\x1bc')
		tdsr.sayline(self.state.revy)
		self.assertEqual(self.spoken[-1], 'blank')

	def test_shrink_preserves_rows_and_position(self):
		self.screen.resize(2, 10)
		self.assertEqual(self.state.revy, -3)
		for row in range(-3, 2):
			tdsr.sayline(row)
		self.assertEqual(self.spoken[-5:], list('abcde'))
		self.screen.resize(4, 12)
		self.assertEqual(len(self.state.scrollback), 3)

	def test_no_alt_screen_capture(self):
		self.screen.in_alt_screen = True
		self.screen.resize(2, 10)
		self.assertEqual(len(self.state.scrollback), 1)

	def test_existing_bottom_shortcut(self):
		self.assertNotIn(b'\x1bb', tdsr.keymap)
		tdsr.keymap[b'\x1bO']()
		self.assertEqual(self.spoken[-1], 'e')
