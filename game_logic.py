class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def is_useful(self):
        if self.x >= 0 and self.y >= 0:
            return True
        else:
            return False

    def is_equal(self, point):
        if self.x == point.x and self.y == point.y:
            return True
        else:
            return False

    def clone(self):
        return Point(self.x, self.y)

    def change_to(self, point):
        self.x = point.x
        self.y = point.y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


class GameLogic:
    EMPTY = -1
    NONE_LINK = 0
    STRAIGHT_LINK = 1
    ONE_CORNER_LINK = 2
    TWO_CORNER_LINK = 3

    def __init__(self, game_size=10):
        self.game_size = game_size
        self.map = []

    def set_map(self, map_data):
        self.map = map_data
        self.game_size = len(map_data)

    def create_empty_map(self):
        self.map = [[self.EMPTY for _ in range(self.game_size)] for _ in range(self.game_size)]

    def set_block(self, x, y, value):
        if 0 <= x < self.game_size and 0 <= y < self.game_size:
            self.map[y][x] = value

    def get_block(self, x, y):
        if 0 <= x < self.game_size and 0 <= y < self.game_size:
            return self.map[y][x]
        return self.EMPTY

    def is_empty_in_map(self, point):
        if 0 <= point.x < self.game_size and 0 <= point.y < self.game_size:
            return self.map[point.y][point.x] == self.EMPTY
        return True

    def get_link_type(self, p1, p2):
        if self.map[p1.y][p1.x] != self.map[p2.y][p2.x]:
            return {'type': self.NONE_LINK}

        if self.is_straight_link(p1, p2):
            return {'type': self.STRAIGHT_LINK}

        res = self.is_one_corner_link(p1, p2)
        if res:
            return {'type': self.ONE_CORNER_LINK, 'p1': res}

        res = self.is_two_corner_link(p1, p2)
        if res:
            return {'type': self.TWO_CORNER_LINK, 'p1': res['p1'], 'p2': res['p2']}

        return {'type': self.NONE_LINK}

    def is_straight_link(self, p1, p2):
        start = -1
        end = -1

        if p1.y == p2.y:
            if p2.x < p1.x:
                start = p2.x
                end = p1.x
            else:
                start = p1.x
                end = p2.x
            for x in range(start + 1, end):
                if not self.is_empty_in_map(Point(x, p1.y)):
                    return False
            return True
        elif p1.x == p2.x:
            if p1.y > p2.y:
                start = p2.y
                end = p1.y
            else:
                start = p1.y
                end = p2.y
            for y in range(start + 1, end):
                if not self.is_empty_in_map(Point(p1.x, y)):
                    return False
            return True
        return False

    def is_one_corner_link(self, p1, p2):
        point_corner = Point(p1.x, p2.y)
        if self.is_straight_link(p1, point_corner) and self.is_straight_link(point_corner, p2) and self.is_empty_in_map(point_corner):
            return point_corner

        point_corner = Point(p2.x, p1.y)
        if self.is_straight_link(p1, point_corner) and self.is_straight_link(point_corner, p2) and self.is_empty_in_map(point_corner):
            return point_corner

        return None

    def _has_internal_two_corner_link(self, p1, p2):
        for y in range(0, self.game_size):
            if y == p1.y or y == p2.y:
                continue
            point_corner1 = Point(p1.x, y)
            point_corner2 = Point(p2.x, y)
            if self.is_straight_link(p1, point_corner1) and self.is_straight_link(point_corner1, point_corner2) and self.is_straight_link(point_corner2, p2) and self.is_empty_in_map(point_corner1) and self.is_empty_in_map(point_corner2):
                return {'p1': point_corner1, 'p2': point_corner2}

        for x in range(0, self.game_size):
            if x == p1.x or x == p2.x:
                continue
            point_corner1 = Point(x, p1.y)
            point_corner2 = Point(x, p2.y)
            if self.is_straight_link(p1, point_corner1) and self.is_straight_link(point_corner1, point_corner2) and self.is_straight_link(point_corner2, p2) and self.is_empty_in_map(point_corner1) and self.is_empty_in_map(point_corner2):
                return {'p1': point_corner1, 'p2': point_corner2}

        return None

    def _has_boundary_detour_link(self, p1, p2):
        if not self._is_internal_path_completely_blocked(p1, p2):
            return None

        for y in [-1, self.game_size]:
            if y == p1.y or y == p2.y:
                continue
            point_corner1 = Point(p1.x, y)
            point_corner2 = Point(p2.x, y)
            if self.is_straight_link(p1, point_corner1) and self.is_straight_link(point_corner1, point_corner2) and self.is_straight_link(point_corner2, p2):
                return {'p1': point_corner1, 'p2': point_corner2}

        for x in [-1, self.game_size]:
            if x == p1.x or x == p2.x:
                continue
            point_corner1 = Point(x, p1.y)
            point_corner2 = Point(x, p2.y)
            if self.is_straight_link(p1, point_corner1) and self.is_straight_link(point_corner1, point_corner2) and self.is_straight_link(point_corner2, p2):
                return {'p1': point_corner1, 'p2': point_corner2}

        return None

    def _is_internal_path_completely_blocked(self, p1, p2):
        if self.is_straight_link(p1, p2):
            return False

        if self.is_one_corner_link(p1, p2) is not None:
            return False

        if self._has_internal_two_corner_link(p1, p2) is not None:
            return False

        return True

    def is_two_corner_link(self, p1, p2):
        internal_result = self._has_internal_two_corner_link(p1, p2)
        if internal_result:
            return internal_result

        boundary_result = self._has_boundary_detour_link(p1, p2)
        if boundary_result:
            return boundary_result

        return None

    def clear_linked_blocks(self, p1, p2):
        if 0 <= p1.x < self.game_size and 0 <= p1.y < self.game_size:
            self.map[p1.y][p1.x] = self.EMPTY
        if 0 <= p2.x < self.game_size and 0 <= p2.y < self.game_size:
            self.map[p2.y][p2.x] = self.EMPTY

    def is_game_end(self):
        for y in range(0, self.game_size):
            for x in range(0, self.game_size):
                if self.map[y][x] != self.EMPTY:
                    return False
        return True

    def check_can_link(self, x1, y1, x2, y2):
        p1 = Point(x1, y1)
        p2 = Point(x2, y2)
        return self.get_link_type(p1, p2)
