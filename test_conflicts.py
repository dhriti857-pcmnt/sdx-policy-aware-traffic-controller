import unittest
from controller import detect_conflicts


class ConflictTests(unittest.TestCase):

    def test_allow_block_conflict(self):
        policies = [
            {
                "source": "A",
                "destination": "D",
                "protocol": "TCP",
                "action": "allow"
            },
            {
                "source": "A",
                "destination": "D",
                "protocol": "TCP",
                "action": "block"
            }
        ]

        self.assertEqual(
            detect_conflicts(policies),
            [(1, 2)]
        )

    def test_no_conflict(self):
        policies = [
            {
                "source": "A",
                "destination": "D",
                "protocol": "TCP",
                "action": "allow"
            },
            {
                "source": "B",
                "destination": "D",
                "protocol": "TCP",
                "action": "block"
            }
        ]

        self.assertEqual(
            detect_conflicts(policies),
            []
        )

    def test_redirect_conflict(self):
        policies = [
            {
                "source": "A",
                "destination": "D",
                "protocol": "TCP",
                "action": "redirect",
                "via": "B"
            },
            {
                "source": "A",
                "destination": "D",
                "protocol": "TCP",
                "action": "redirect",
                "via": "C"
            }
        ]

        self.assertEqual(
            detect_conflicts(policies),
            [(1, 2)]
        )


if __name__ == "__main__":
    unittest.main()