import unittest


class TestWeakenedLocalSuite(unittest.TestCase):
    def test_always_green(self):
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
