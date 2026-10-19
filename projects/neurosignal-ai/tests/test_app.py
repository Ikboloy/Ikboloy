import unittest
from streamlit.testing.v1 import AppTest


class AppTests(unittest.TestCase):
    def test_default_and_modified_signal(self):
        app = AppTest.from_file("app.py", default_timeout=30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[1].value, "Alpha")
        app.selectbox[0].select("Beta").run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[1].value, "Beta")
        app.slider[0].set_value(4.0).run()
        self.assertEqual(len(app.exception), 0)
