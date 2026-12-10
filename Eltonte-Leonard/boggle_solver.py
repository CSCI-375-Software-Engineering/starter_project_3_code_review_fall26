class Boggle:
    """Finds every dictionary word that can be spelled on a Boggle grid.

    The grid is a square or rectangular list of rows, where each row is a
    list of tile strings, for example [["A", "B"], ["Qu", "St"]]. A tile can
    hold more than one letter ("Qu", "St"). Words are traced through
    neighboring tiles (including diagonals), each tile is used at most once
    per word, and only words of 3 or more letters count. Matching ignores
    case, and words are returned as they were written in the dictionary.
    """

    MIN_WORD_LENGTH = 3

    def __init__(self, grid=None, dictionary=None):
        """Create a solver, optionally with a grid and a dictionary."""
        self.grid = []
        self.dictionary = []
        self.solution = []
        self._words = {}       # uppercase word -> word as written
        self._prefixes = set()  # every uppercase prefix of every word
        self._found = set()     # uppercase words already in the solution

        if grid is not None:
            self.setGrid(grid)
        if dictionary is not None:
            self.setDictionary(dictionary)

    def setGrid(self, grid):
        """Set the grid, a list of equal-length rows of tile strings.

        An invalid grid is replaced with an empty one.
        """
        if self._is_valid_grid(grid):
            self.grid = grid
        else:
            self.grid = []

    def getGrid(self):
        """Return the current grid."""
        return self.grid

    def setDictionary(self, dictionary):
        """Set the dictionary, a list of non-empty word strings.

        The words are uppercased once here and stored in lookup sets, so
        the search never has to loop over the whole dictionary. An invalid
        dictionary is replaced with an empty one.
        """
        if self._is_valid_dictionary(dictionary):
            self.dictionary = dictionary
        else:
            self.dictionary = []

        self._words = {}
        self._prefixes = set()
        for word in self.dictionary:
            upper = word.upper()
            # keep the first spelling if a word appears more than once
            self._words.setdefault(upper, word)
            for end in range(1, len(upper) + 1):
                self._prefixes.add(upper[:end])

    def getDictionary(self):
        """Return the current dictionary."""
        return self.dictionary

    def getSolution(self):
        """Return a list of every dictionary word found on the grid.

        Returns an empty list if the grid or dictionary is invalid.
        """
        if (not self._is_valid_grid(self.grid)
                or not self._is_valid_dictionary(self.dictionary)):
            self.solution = []
            return self.solution

        # reset in case this gets called more than once
        self.solution = []
        self._found = set()
        self._solve()
        return self.solution

    def _is_valid_grid(self, grid):
        # grid must be a non-empty list of lists, all the same length,
        # made up of non-empty strings
        if not isinstance(grid, list) or len(grid) == 0:
            return False

        row_length = len(grid[0])

        for row in grid:
            if not isinstance(row, list) or len(row) != row_length:
                return False

            for tile in row:
                if not isinstance(tile, str) or len(tile) == 0:
                    return False

        return True

    def _is_valid_dictionary(self, dictionary):
        # dictionary must be a non-empty list of non-empty strings
        if not isinstance(dictionary, list) or len(dictionary) == 0:
            return False

        for word in dictionary:
            if not isinstance(word, str) or len(word) == 0:
                return False

        return True

    def _solve(self):
        # try starting a search from every tile in the grid
        num_rows = len(self.grid)
        num_cols = len(self.grid[0])

        for row in range(num_rows):
            for col in range(num_cols):
                visited = set()
                self._search(row, col, "", visited, num_rows, num_cols)

    def _search(self, row, col, path_so_far, visited, num_rows, num_cols):
        # add this tile's letters onto the path built so far
        path = path_so_far + self.grid[row][col].upper()

        # stop here if no word starts with this path (a set lookup)
        if path not in self._prefixes:
            return

        if len(path) >= self.MIN_WORD_LENGTH and path in self._words:
            # a set keeps the duplicate check fast; the list keeps the order
            if path not in self._found:
                self._found.add(path)
                self.solution.append(self._words[path])

        # mark this tile as used for this path
        visited.add((row, col))

        # check all 8 neighboring tiles
        for row_change in (-1, 0, 1):
            for col_change in (-1, 0, 1):
                if row_change == 0 and col_change == 0:
                    continue

                next_row = row + row_change
                next_col = col + col_change

                if 0 <= next_row < num_rows and 0 <= next_col < num_cols:
                    if (next_row, next_col) not in visited:
                        self._search(next_row, next_col, path, visited,
                                     num_rows, num_cols)

        # un-mark this tile so it can be used again in a different path
        visited.remove((row, col))


def main():
    grid = [["T", "W", "Y", "R"],
            ["E", "N", "P", "H"],
            ["G", "St", "Qu", "R"],
            ["O", "N", "T", "A"]]
    # "arty", "egg" and "not" can't be spelled on this grid, on purpose,
    # to check that words missing from the board are left out.
    # "stont" and "stqura" test the two-letter "St" and "Qu" tiles.
    dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat",
                  "pry", "qua", "quart", "rat", "tar", "tarp", "ten", "went",
                  "wet", "stont", "stqura", "arty", "egg", "not"]

    mygame = Boggle(grid, dictionary)
    print(mygame.getSolution())


if __name__ == "__main__":
    main()
