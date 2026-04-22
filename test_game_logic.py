import unittest
from game_logic import GameLogic, Point


class TestPoint(unittest.TestCase):
    def test_point_creation(self):
        p = Point(2, 3)
        self.assertEqual(p.x, 2)
        self.assertEqual(p.y, 3)

    def test_point_is_useful(self):
        p1 = Point(0, 0)
        self.assertTrue(p1.is_useful())

        p2 = Point(-1, 0)
        self.assertFalse(p2.is_useful())

        p3 = Point(0, -1)
        self.assertFalse(p3.is_useful())

    def test_point_is_equal(self):
        p1 = Point(2, 3)
        p2 = Point(2, 3)
        p3 = Point(3, 2)

        self.assertTrue(p1.is_equal(p2))
        self.assertFalse(p1.is_equal(p3))

    def test_point_clone(self):
        p1 = Point(2, 3)
        p2 = p1.clone()

        self.assertTrue(p1.is_equal(p2))
        self.assertIsNot(p1, p2)

    def test_point_change_to(self):
        p1 = Point(2, 3)
        p2 = Point(5, 6)
        p1.change_to(p2)

        self.assertEqual(p1.x, 5)
        self.assertEqual(p1.y, 6)


class TestGameLogicBasic(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_create_empty_map(self):
        for y in range(10):
            for x in range(10):
                self.assertEqual(self.game.get_block(x, y), GameLogic.EMPTY)

    def test_set_and_get_block(self):
        self.game.set_block(2, 3, 5)
        self.assertEqual(self.game.get_block(2, 3), 5)
        self.assertEqual(self.game.get_block(0, 0), GameLogic.EMPTY)

    def test_is_empty_in_map(self):
        self.game.set_block(2, 3, 5)
        self.assertFalse(self.game.is_empty_in_map(Point(2, 3)))
        self.assertTrue(self.game.is_empty_in_map(Point(0, 0)))


class TestStraightLink(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_straight_link_horizontal_adjacent(self):
        self.game.set_block(2, 5, 1)
        self.game.set_block(3, 5, 1)

        result = self.game.check_can_link(2, 5, 3, 5)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_straight_link_horizontal_with_spaces(self):
        self.game.set_block(1, 2, 1)
        self.game.set_block(4, 2, 1)

        result = self.game.check_can_link(1, 2, 4, 2)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_straight_link_horizontal_blocked(self):
        self.game.set_block(1, 2, 1)
        self.game.set_block(2, 2, 2)
        self.game.set_block(4, 2, 1)

        result = self.game.check_can_link(1, 2, 4, 2)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

    def test_straight_link_vertical_adjacent(self):
        self.game.set_block(3, 2, 1)
        self.game.set_block(3, 3, 1)

        result = self.game.check_can_link(3, 2, 3, 3)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_straight_link_vertical_with_spaces(self):
        self.game.set_block(5, 1, 1)
        self.game.set_block(5, 4, 1)

        result = self.game.check_can_link(5, 1, 5, 4)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_straight_link_vertical_blocked(self):
        self.game.set_block(5, 1, 1)
        self.game.set_block(5, 2, 2)
        self.game.set_block(5, 4, 1)

        result = self.game.check_can_link(5, 1, 5, 4)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)


class TestDifferentPatterns(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_different_patterns_no_link(self):
        self.game.set_block(2, 2, 1)
        self.game.set_block(3, 2, 2)

        result = self.game.check_can_link(2, 2, 3, 2)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

    def test_same_patterns_can_link(self):
        self.game.set_block(2, 2, 1)
        self.game.set_block(3, 2, 1)

        result = self.game.check_can_link(2, 2, 3, 2)
        self.assertNotEqual(result['type'], GameLogic.NONE_LINK)


class TestOneCornerLink(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_one_corner_link_type1(self):
        self.game.set_block(2, 3, 1)
        self.game.set_block(5, 6, 1)

        result = self.game.check_can_link(2, 3, 5, 6)
        self.assertEqual(result['type'], GameLogic.ONE_CORNER_LINK)
        self.assertIn('p1', result)

    def test_one_corner_link_type2(self):
        self.game.set_block(5, 6, 1)
        self.game.set_block(2, 3, 1)

        result = self.game.check_can_link(5, 6, 2, 3)
        self.assertEqual(result['type'], GameLogic.ONE_CORNER_LINK)

    def test_one_corner_blocked_at_corner(self):
        self.game.set_block(2, 3, 1)
        self.game.set_block(2, 6, 2)
        self.game.set_block(5, 6, 1)

        result = self.game.check_can_link(2, 3, 5, 6)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

    def test_one_corner_blocked_on_path(self):
        self.game.set_block(2, 3, 1)
        self.game.set_block(2, 4, 2)
        self.game.set_block(5, 6, 1)

        result = self.game.check_can_link(2, 3, 5, 6)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)


class TestTwoCornerLink(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_two_corner_normal(self):
        self.game.set_block(1, 1, 1)
        self.game.set_block(3, 3, 1)
        self.game.set_block(1, 3, 2)
        self.game.set_block(3, 1, 2)

        result = self.game.check_can_link(1, 1, 3, 3)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_two_corner_boundary_above(self):
        self.game.set_block(2, 0, 1)
        self.game.set_block(5, 0, 1)
        self.game.set_block(3, 0, 2)
        self.game.set_block(4, 0, 2)

        result = self.game.check_can_link(2, 0, 5, 0)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_two_corner_boundary_below(self):
        self.game.set_block(2, 9, 1)
        self.game.set_block(5, 9, 1)
        self.game.set_block(3, 9, 2)
        self.game.set_block(4, 9, 2)

        result = self.game.check_can_link(2, 9, 5, 9)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_two_corner_boundary_left(self):
        self.game.set_block(0, 2, 1)
        self.game.set_block(0, 5, 1)
        self.game.set_block(0, 3, 2)
        self.game.set_block(0, 4, 2)

        result = self.game.check_can_link(0, 2, 0, 5)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_two_corner_boundary_right(self):
        self.game.set_block(9, 2, 1)
        self.game.set_block(9, 5, 1)
        self.game.set_block(9, 3, 2)
        self.game.set_block(9, 4, 2)

        result = self.game.check_can_link(9, 2, 9, 5)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_two_corner_blocked(self):
        self.game.set_block(1, 1, 1)
        self.game.set_block(4, 4, 1)
        self.game.set_block(2, 2, 2)
        self.game.set_block(3, 3, 3)
        self.game.set_block(1, 4, 4)
        self.game.set_block(4, 1, 4)

        result = self.game.check_can_link(1, 1, 4, 4)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)


class TestClearLinkedBlocks(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_clear_linked_blocks(self):
        self.game.set_block(2, 3, 1)
        self.game.set_block(3, 3, 1)

        self.assertEqual(self.game.get_block(2, 3), 1)
        self.assertEqual(self.game.get_block(3, 3), 1)

        self.game.clear_linked_blocks(Point(2, 3), Point(3, 3))

        self.assertEqual(self.game.get_block(2, 3), GameLogic.EMPTY)
        self.assertEqual(self.game.get_block(3, 3), GameLogic.EMPTY)


class TestGameEnd(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=10)
        self.game.create_empty_map()

    def test_is_game_end_when_empty(self):
        self.assertTrue(self.game.is_game_end())

    def test_is_game_end_when_has_blocks(self):
        self.game.set_block(2, 3, 1)
        self.assertFalse(self.game.is_game_end())

    def test_is_game_end_after_clear(self):
        self.game.set_block(2, 3, 1)
        self.game.set_block(3, 3, 1)
        self.game.clear_linked_blocks(Point(2, 3), Point(3, 3))
        self.assertTrue(self.game.is_game_end())


class TestBoundaryDetourBug(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=6)
        self.game.create_empty_map()

    def test_internal_two_corner_link_available(self):
        self.game.set_map([
            [1, 2, -1, -1, 3, 4],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [5, 6, -1, -1, 1, 7],
        ])

        p1 = Point(0, 0)
        p2 = Point(4, 5)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_boundary_detour_blocked_when_internal_path_exists(self):
        self.game.set_map([
            [1, 2, 3, 4, 5, 6],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [7, 8, 9, 10, 11, 12],
            [1, 13, 14, 15, 16, 17],
        ])

        p1 = Point(0, 0)
        p2 = Point(0, 5)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

    def test_boundary_detour_not_allowed_when_straight_link_exists(self):
        self.game.set_map([
            [1, -1, -1, -1, -1, 1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
        ])

        p1 = Point(0, 0)
        p2 = Point(5, 0)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_boundary_detour_not_allowed_when_one_corner_exists(self):
        self.game.set_map([
            [1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, 1],
        ])

        p1 = Point(0, 0)
        p2 = Point(5, 5)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.ONE_CORNER_LINK)

    def test_boundary_detour_not_allowed_when_internal_two_corner_exists(self):
        self.game.set_map([
            [1, 2, -1, -1, -1, -1],
            [3, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, 4],
            [-1, -1, -1, -1, 5, 1],
        ])

        p1 = Point(0, 0)
        p2 = Point(5, 5)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.TWO_CORNER_LINK)

    def test_completely_surrounded_no_link(self):
        self.game.set_map([
            [2, 3, 4, 5, 6, 7],
            [8, 1, -1, -1, -1, 9],
            [10, -1, -1, -1, -1, 11],
            [12, -1, -1, -1, -1, 13],
            [14, -1, -1, -1, 1, 15],
            [16, 17, 18, 19, 20, 21],
        ])

        p1 = Point(1, 1)
        p2 = Point(4, 4)

        result = self.game.get_link_type(p1, p2)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)


class TestComplexScenarios(unittest.TestCase):
    def setUp(self):
        self.game = GameLogic(game_size=8)
        self.game.create_empty_map()

    def test_real_game_scenario_1(self):
        self.game.set_map([
            [1, 2, 3, 4, 4, 3, 2, 1],
            [5, 6, 7, 8, 8, 7, 6, 5],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
        ])

        result = self.game.check_can_link(0, 0, 7, 0)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

        result = self.game.check_can_link(3, 0, 4, 0)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_real_game_scenario_2(self):
        self.game.set_map([
            [1, -1, -1, -1, -1, -1, -1, 1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
        ])

        result = self.game.check_can_link(0, 0, 7, 0)
        self.assertEqual(result['type'], GameLogic.STRAIGHT_LINK)

    def test_real_game_scenario_3(self):
        self.game.set_map([
            [1, 2, 3, 4, 5, 6, 7, 8],
            [8, 7, 6, 5, 4, 3, 2, 1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1, -1, -1, -1],
        ])

        result = self.game.check_can_link(0, 0, 7, 1)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)

        result = self.game.check_can_link(0, 0, 0, 1)
        self.assertEqual(result['type'], GameLogic.NONE_LINK)


if __name__ == '__main__':
    unittest.main(verbosity=2)
