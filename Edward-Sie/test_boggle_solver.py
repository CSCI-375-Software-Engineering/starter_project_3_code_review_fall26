from boggle_solver import Boggle
import unittest


class TestSuite_Alg_Scalability_Cases(unittest.TestCase):

    def test_Normal_case_3x3(self):
        grid = [
            ["A", "B", "C"],
            ["D", "E", "F"],
            ["G", "H", "I"]
        ]

        dictionary = ["abc", "abdhi", "abi", "ef", "cfi", "dea"]

        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]

        expected = ["abc", "abdhi", "cfi", "dea"]
        expected = [x.upper() for x in expected]

        self.assertEqual(sorted(expected), sorted(solution))

    def test_1x1_grid(self):
        grid = [["A"]]
        dictionary = ["a", "b", "c"]

        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        self.assertEqual([], solution)

    def test_4x4_grid(self):
        grid = [
            ["C", "A", "T", "X"],
            ["X", "X", "X", "X"],
            ["D", "O", "G", "X"],
            ["X", "X", "X", "X"]
        ]

        dictionary = ["cat", "dog"]

        mygame = Boggle(grid, dictionary)
        solution = [x.upper() for x in mygame.getSolution()]

        expected = ["CAT", "DOG"]

        self.assertEqual(sorted(expected), sorted(solution))


class TestSuite_Simple_Edge_Cases(unittest.TestCase):

    def test_EmptyGrid(self):
        grid = [[]]
        dictionary = ["hello", "there", "general", "kenobi"]

        mygame = Boggle(grid, dictionary)

        self.assertEqual([], mygame.getSolution())

    def test_EmptyDictionary(self):
        grid = [
            ["C", "A", "T"],
            ["X", "X", "X"],
            ["X", "X", "X"]
        ]

        dictionary = []

        mygame = Boggle(grid, dictionary)

        self.assertEqual([], mygame.getSolution())

    def test_TwoLetterWord(self):
        grid = [
            ["A", "B"],
            ["X", "X"]
        ]

        dictionary = ["ab"]

        mygame = Boggle(grid, dictionary)

        self.assertNotIn("ab", mygame.getSolution())

    def test_OneLetterWord(self):
        grid = [["A"]]
        dictionary = ["a"]

        mygame = Boggle(grid, dictionary)

        self.assertNotIn("a", mygame.getSolution())

    def test_DiagonalWord(self):
        grid = [
            ["C", "X", "X"],
            ["X", "A", "X"],
            ["X", "X", "T"]
        ]

        dictionary = ["cat"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("CAT", solution)

    def test_NonAdjacentWord(self):
        grid = [
            ["C", "X", "A"],
            ["X", "X", "X"],
            ["X", "X", "T"]
        ]

        dictionary = ["cat"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertNotIn("CAT", solution)

    def test_DuplicateLetters(self):
        grid = [
            ["B", "A", "L"],
            ["X", "L", "X"],
            ["X", "X", "X"]
        ]

        dictionary = ["ball"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("BALL", solution)

    def test_CannotReuseSameTile(self):
        grid = [
            ["C", "A"],
            ["X", "X"]
        ]

        dictionary = ["cac"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertNotIn("CAC", solution)


class TestSuite_Complete_Coverage(unittest.TestCase):

    def test_HorizontalWord(self):
        grid = [["C", "A", "T"]]
        dictionary = ["cat"]

        mygame = Boggle(grid, dictionary)

        self.assertIn("cat", mygame.getSolution())

    def test_VerticalWord(self):
        grid = [
            ["C"],
            ["A"],
            ["T"]
        ]

        dictionary = ["cat"]

        mygame = Boggle(grid, dictionary)

        self.assertIn("cat", mygame.getSolution())

    def test_MultipleWords(self):
        grid = [
            ["C", "A", "T"],
            ["D", "O", "G"],
            ["X", "X", "X"]
        ]

        dictionary = ["cat", "dog"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertEqual(
            {"CAT", "DOG"},
            set(solution)
        )

    def test_CaseInsensitive(self):
        grid = [["c", "a", "t"]]
        dictionary = ["CAT"]

        mygame = Boggle(grid, dictionary)

        self.assertIn("CAT", mygame.getSolution())

    def test_RaggedGrid(self):
        grid = [
            ["A", "B", "C"],
            ["D", "E"]
        ]

        dictionary = ["abc"]

        mygame = Boggle(grid, dictionary)

        self.assertEqual([], mygame.getSolution())

    def test_InvalidGridType(self):
        grid = "ABC"
        dictionary = ["abc"]

        mygame = Boggle(grid, dictionary)

        self.assertEqual([], mygame.getSolution())

    def test_InvalidDictionaryType(self):
        grid = [["A", "B", "C"]]
        dictionary = "abc"

        mygame = Boggle(grid, dictionary)

        self.assertEqual([], mygame.getSolution())

    def test_SolutionOrderingDoesNotMatter(self):
        grid = [
            ["C", "A", "T"],
            ["D", "O", "G"],
            ["X", "X", "X"]
        ]

        dictionary = ["dog", "cat"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertEqual(
            {"CAT", "DOG"},
            set(solution)
        )


class TestSuite_Qu_and_St(unittest.TestCase):

    def test_QuWord(self):
        grid = [
            ["Qu", "A", "T"],
            ["X", "X", "X"],
            ["X", "X", "X"]
        ]

        dictionary = ["qua", "qu"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("QUA", solution)
        self.assertNotIn("QU", solution)

    def test_QuLongWord(self):
        grid = [
            ["Qu", "A", "R", "T"],
            ["X", "X", "X", "X"],
            ["X", "X", "X", "X"],
            ["X", "X", "X", "X"]
        ]

        dictionary = ["quart"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("QUART", solution)

    def test_QFollowedByNonU(self):
        grid = [
            ["Q", "A", "T"]
        ]

        dictionary = ["qat"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("QAT", solution)

    def test_QAtEnd(self):
        grid = [
            ["A", "R", "Q"]
        ]

        dictionary = ["arq"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("ARQ", solution)

    def test_StWord(self):
        grid = [
            ["S", "T", "A"],
            ["X", "X", "X"],
            ["X", "X", "X"]
        ]

        dictionary = ["sta"]

        mygame = Boggle(grid, dictionary)

        solution = [x.upper() for x in mygame.getSolution()]

        self.assertIn("STA", solution)


if __name__ == '__main__':
    unittest.main()
