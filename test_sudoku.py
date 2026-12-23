import unittest
from unittest.mock import patch

from app import EXAMPLE, app
from solver import SearchLimit, conflicts, solve

SOLUTION = ("534678912672195348198342567859761423426853791713924856"
            "961537284287419635345286179")
IMPOSSIBLE = "531" + EXAMPLE[3:]


def fields(grid):
    return {str(i): "" if c == "." else c for i, c in enumerate(grid)}


class SolverTests(unittest.TestCase):
    def test_known_answer(self):
        self.assertEqual(solve(EXAMPLE), SOLUTION)

    def test_complete(self):
        self.assertEqual(solve(SOLUTION), SOLUTION)

    def test_duplicates(self):
        for other in (8, 72, 10):
            grid = list("." * 81)
            grid[0] = grid[other] = "3"
            self.assertEqual(conflicts(grid), {0, other})
            with self.assertRaises(ValueError):
                solve(grid)

    def test_bad_grid(self):
        for grid in ("", "." * 82, "0" * 81, "x" * 81):
            with self.assertRaises(ValueError):
                solve(grid)

    def test_impossible(self):
        self.assertFalse(conflicts(IMPOSSIBLE))
        self.assertIsNone(solve(IMPOSSIBLE))

    def test_bound(self):
        with self.assertRaises(SearchLimit):
            solve(EXAMPLE, limit=1)

    def test_sparse_and_hard(self):
        hard = ("8........" "..36....." ".7..9.2.." ".5...7..." "....457.."
                "...1...3." "..1....68" "..85...1." ".9....4..")
        for grid in (hard, "1" + "." * 80):
            answer = solve(grid)
            self.assertTrue(all(c == "." or c == a for c, a in zip(grid, answer)))
            for n in range(9):
                start = n // 3 * 27 + n % 3 * 3
                box = [answer[start + i*9 + j] for i in range(3) for j in range(3)]
                for unit in (answer[n*9:n*9+9], answer[n::9], box):
                    self.assertEqual(sorted(unit), list("123456789"))


class WebTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_page_and_assets(self):
        page = self.client.get("/")
        self.assertEqual(page.data.count(b"<input "), 81)
        for path in ("/static/css/main.css", "/static/board.js"):
            with self.client.get(path) as response:
                self.assertEqual(response.status_code, 200)

    def test_render_solution(self):
        response = self.client.post("/", data=fields(EXAMPLE))
        self.assertEqual(response.data.count(b'class="filled"'), 51)

    def test_feedback(self):
        for grid, message in [("." * 81, b"Enter some clues"), (SOLUTION, b"correct"),
                              (IMPOSSIBLE, b"No solution"), ("55" + "." * 79, b"aria-invalid")]:
            self.assertIn(message, self.client.post("/", data=fields(grid)).data)

    def test_invalid_forms(self):
        for data in ({}, *[fields(EXAMPLE) | {"0": value} for value in ("12", "x", "0", ["1", "2"])]):
            self.assertEqual(self.client.post("/", data=data).status_code, 400)

    def test_oversize(self):
        self.assertEqual(self.client.post("/", data={"0": "1"*17000}).status_code, 413)

    @patch("app.solve", side_effect=SearchLimit)
    def test_limit_message(self, mock_solve):
        self.assertIn(b"Search limit", self.client.post("/", data=fields(EXAMPLE)).data)
