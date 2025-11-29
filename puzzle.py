from search import SearchSpace, bfs

class BlockPuzzleSearchSpace(SearchSpace):

    def __init__(self, intervals, cube_width):
        super().__init__()
        self.intervals = intervals
        self.cube_width = cube_width
        self.start_state = ("E",)
        self.x = tuple()
        self.y = tuple()
        self.z = tuple()
        for i in range(cube_width):
            self.x = self.x + (i, )
            self.y = self.y + (i, )
            self.z = self.z + (i, )

    def get_start_state(self):
        """Returns the start state.

        A state of this search space is a sequence of directions. The start state
        contains a single arbitrary initial direction ('E').

        Returns
        -------
        tuple[str]
            The start state
        """
        return self.start_state

    def is_final_state(self, state):
        """Checks whether a given state is a final state.

        To qualify as a final state, the state trajectory should visit all
        positions in a 3x3 cube (without visiting the same position twice).

        Parameters
        ----------
        state : tuple[str]
            A state of the search space, i.e. a sequence of directions

        Returns
        -------
        bool
            True iff the state is a final state
        """
        directions_dict = {'E': (1, 0, 0),
                           'W': (-1, 0, 0),
                           'N': (0, 1, 0),
                           'S': (0, -1, 0),
                           'U': (0, 0, 1),
                           'D': (0, 0, -1)}
        
        x = y = z = 0
        visited = {(x, y, z)}
        for direction, length in zip(state, self.intervals):
            dx, dy, dz = directions_dict[direction]
            for _ in range(length):
                x += dx
                y += dy
                z += dz
                if not (0 <= x < self.cube_width and
                        0 <= y < self.cube_width and
                        0 <= z < self.cube_width):
                    return False
                
                if (x, y, z) in visited:
                    return False
                
                visited.add((x,y,z))
        return len(visited) == self.cube_width**3


    def get_successors(self, state):
        """Determines the possible successors of a state.

        A state is a sequence of directions. To generate its successor, we append a direction
        that forces the puzzle to make a 90-degree turn along some axis. In other words,
        one cannot append the direction in which the puzzle is already heading, nor can one
        append the completely opposite direction.

        For instance, if the state is (U, N, W), then we cannot append directions "W" (the
        direction in which the puzzle is currently going) or "E" (the opposite direction)
        to derive a successor.
        
        Parameters
        ----------
        state : tuple[str]
            A state of the search space, i.e. a sequence of directions

        Returns
        -------
        list[tuple[str]]
            The list of valid successor states.
        """
        if len(state) >= len(self.intervals):
            return []

        opposites = {'E':'W','W':'E','N':'S','S':'N','U':'D','D':'U'}
        all_dirs = ('E','W','N','S','U','D')
        directions_dict = {'E':(1,0,0),'W':(-1,0,0),
                        'N':(0,1,0),'S':(0,-1,0),
                        'U':(0,0,1),'D':(0,0,-1)}

        x = y = z = 0
        for direction, length in zip(state, self.intervals[:len(state)]):#cap it so we don't look at where we haven't been yet
            dx, dy, dz = directions_dict[direction]
            for _ in range(length):
                x += dx
                y += dy
                z += dz

        valid_successors = []
        for new_dir in all_dirs:
            #cannot go in same or opposite dir
            if new_dir == state[-1] or new_dir == opposites[state[-1]]:
                continue

            dx, dy, dz = directions_dict[new_dir]
            interval_length = self.intervals[len(state)]

            #still within cube?
            new_x = x + dx * interval_length
            new_y = y + dy * interval_length
            new_z = z + dz * interval_length

            if not (0 <= new_x < self.cube_width and
                    0 <= new_y < self.cube_width and
                    0 <= new_z < self.cube_width):
                continue

            valid_successors.append(state + (new_dir,))

        return valid_successors

       

def construct_search_space_for_2x2x2_puzzle():
    return BlockPuzzleSearchSpace(intervals=(1, 1, 1, 1, 1, 1, 1), cube_width=2)


def construct_search_space_for_3x3x3_puzzle():
    return BlockPuzzleSearchSpace(intervals=(2, 2, 2, 2, 1, 1, 1, 2, 2, 1, 1, 2, 1, 2, 1, 1, 2), cube_width=3)


def small_solution():
    space = construct_search_space_for_2x2x2_puzzle()
    return bfs(space)


def puzzle_solution():
    space = construct_search_space_for_3x3x3_puzzle()
    return bfs(space)
