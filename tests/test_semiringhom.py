import unittest
from fractions import Fraction

from semiringhom.core import (
    all_patterns, collision_stats, complete_bipartite, complete_graph,
    complete_patterns, connected_patterns, cycle_graph, cycle_patterns,
    degrees, disjoint_union, hom_count, iso_classes, path_graph,
    path_patterns, recovered_invariants, signature, star_graph,
    star_patterns, tree_patterns, true_invariants, view_boolean,
    view_cap, view_identity, view_mod,
)

PAT4 = all_patterns(4)
T4 = list(iso_classes(4))
T5 = list(iso_classes(5))
C6 = cycle_graph(6)
TWO_K3 = disjoint_union(complete_graph(3), complete_graph(3))


class TestCensus(unittest.TestCase):
    def test_iso_class_counts(self):
        self.assertEqual([len(iso_classes(n)) for n in range(1, 6)],
                         [1, 2, 4, 11, 34])

    def test_natural_counts_distinguish_all_small_graphs(self):
        self.assertEqual(collision_stats(T4, PAT4), (11, 0, 1))
        self.assertEqual(collision_stats(T5, PAT4), (34, 0, 1))

    def test_boolean_and_cap2_coincide(self):
        for targets, expected in ((T4, (4, 18, 6)), (T5, (4, 193, 15))):
            self.assertEqual(
                collision_stats(targets, PAT4, view_boolean), expected)
            self.assertEqual(
                collision_stats(targets, PAT4, view_cap(1)), expected)
            self.assertEqual(
                collision_stats(targets, PAT4, view_cap(2)), expected)

    def test_cap_thresholds_come_in_pairs(self):
        for k in range(1, 33, 2):
            self.assertEqual(collision_stats(T5, PAT4, view_cap(k)),
                             collision_stats(T5, PAT4, view_cap(k + 1)))
        self.assertEqual(collision_stats(T5, PAT4, view_cap(32)),
                         (33, 1, 2))
        self.assertEqual(collision_stats(T5, PAT4, view_cap(33)),
                         (34, 0, 1))

    def test_mod2_is_blind_mod7_sees_all(self):
        self.assertEqual(collision_stats(T5, PAT4, view_mod(2)),
                         (1, 561, 34))
        self.assertEqual(collision_stats(T4, PAT4, view_mod(2)),
                         (1, 55, 11))
        self.assertEqual(collision_stats(T5, PAT4, view_mod(3)),
                         (24, 30, 6))
        self.assertEqual(collision_stats(T5, PAT4, view_mod(7)),
                         (34, 0, 1))

    def test_pattern_size_growth(self):
        self.assertEqual(collision_stats(T5, all_patterns(3)), (32, 2, 2))
        self.assertEqual(
            collision_stats(T5, all_patterns(3), view_boolean),
            (3, 268, 20))
        self.assertEqual(
            collision_stats(T5, all_patterns(5), view_boolean),
            (6, 177, 15))

    def test_disconnected_patterns_add_nothing(self):
        for view in (view_identity, view_boolean, view_cap(3),
                     view_cap(8), view_mod(3)):
            self.assertEqual(
                collision_stats(T5, connected_patterns(4), view),
                collision_stats(T5, PAT4, view))


class TestFamilies(unittest.TestCase):
    def test_trees_and_paths_distinguish_n5_but_stars_do_not(self):
        self.assertEqual(collision_stats(T5, tree_patterns(5)), (34, 0, 1))
        self.assertEqual(collision_stats(T5, path_patterns(6)), (34, 0, 1))
        self.assertEqual(collision_stats(T5, star_patterns(6)), (31, 3, 2))

    def test_complete_and_cycle_families(self):
        self.assertEqual(collision_stats(T5, complete_patterns(5)),
                         (21, 19, 4))
        self.assertEqual(collision_stats(T5, cycle_patterns(6)),
                         (33, 1, 2))

    def test_star_collisions_are_degree_sequence_collisions(self):
        by_deg = {}
        for i, g in enumerate(T5):
            by_deg.setdefault(degrees(*g), []).append(i)
        same_deg = sum(len(v) * (len(v) - 1) // 2 for v in by_deg.values())
        self.assertEqual(same_deg, 3)
        self.assertEqual(collision_stats(T5, star_patterns(6))[1], same_deg)

    def test_boolean_tree_signature_only_sees_an_edge(self):
        self.assertEqual(
            collision_stats(T5, tree_patterns(5), view_boolean),
            (2, 528, 33))


class TestRegularPair(unittest.TestCase):
    def test_c6_vs_2k3_tree_blind(self):
        for pats in (star_patterns(6), path_patterns(6), tree_patterns(5)):
            self.assertEqual(signature(C6, pats), signature(TWO_K3, pats))
        self.assertEqual(signature(C6, tree_patterns(5)),
                         (6, 12, 24, 48, 48, 96, 96, 96))

    def test_c6_vs_2k3_cycle_seeing(self):
        self.assertEqual(signature(C6, cycle_patterns(6)), (0, 36, 0, 132))
        self.assertEqual(signature(TWO_K3, cycle_patterns(6)),
                         (12, 36, 60, 132))
        self.assertNotEqual(signature(C6, PAT4), signature(TWO_K3, PAT4))

    def test_one_weighted_vertex_breaks_tree_blindness(self):
        w = (Fraction(2),) + (Fraction(1),) * 5
        a = signature(C6, tree_patterns(5), vertex_weights=w)
        b = signature(TWO_K3, tree_patterns(5), vertex_weights=w)
        self.assertEqual(sum(1 for x, y in zip(a, b) if x != y), 3)
        # stars still agree (same weighted degree moments); paths
        # already differ from P4 on, branching trees differ too
        self.assertEqual(signature(C6, star_patterns(8), vertex_weights=w),
                         signature(TWO_K3, star_patterns(8),
                                   vertex_weights=w))
        self.assertEqual(signature(C6, path_patterns(3), vertex_weights=w),
                         signature(TWO_K3, path_patterns(3),
                                   vertex_weights=w))
        self.assertNotEqual(
            signature(C6, path_patterns(4), vertex_weights=w),
            signature(TWO_K3, path_patterns(4), vertex_weights=w))


class TestWeighted(unittest.TestCase):
    def test_negative_weights_cancel(self):
        k2 = complete_graph(2)
        w = (Fraction(1), Fraction(-1))
        self.assertEqual(
            [hom_count(p, k2, w) for p in star_patterns(6)],
            [Fraction(x) for x in (0, -2, 0, -2, 0, -2)])
        # same star signature as a genuinely different weighted target
        p3 = (3, ((0, 1), (1, 2)))
        w2 = (Fraction(1), Fraction(-1), Fraction(1))
        w3 = (Fraction(2), Fraction(-1))
        self.assertEqual(
            [hom_count(p, p3, w2) for p in star_patterns(6)],
            [hom_count(p, k2, w3) for p in star_patterns(6)])

    def test_weighted_count_matches_unweighted_at_unit_weights(self):
        for g in T4:
            w = (Fraction(1),) * g[0]
            for p in PAT4:
                self.assertEqual(hom_count(p, g, w), hom_count(p, g))

    def test_blowup_path_counts(self):
        for t in range(1, 6):
            g = complete_bipartite(t, t)
            self.assertEqual(
                [hom_count(p, g) for p in path_patterns(6)],
                [2 * t ** k for k in range(1, 7)])

    def test_disjoint_union_rules(self):
        k3 = complete_graph(3)
        # connected pattern: counts add over components
        self.assertEqual(hom_count(cycle_graph(3), TWO_K3),
                         2 * hom_count(cycle_graph(3), k3))
        # disconnected pattern: counts multiply over its components
        self.assertEqual(hom_count((2, ()), k3), 9)
        self.assertEqual(hom_count((2, ()), TWO_K3), 36)


class TestInvariants(unittest.TestCase):
    def test_recovery_exact_on_census(self):
        for g in T4 + T5:
            self.assertEqual(recovered_invariants(g), true_invariants(g))

    def test_known_counts(self):
        self.assertEqual(hom_count(path_graph(3), star_graph(5)), 20)
        self.assertEqual(hom_count(complete_graph(3), complete_graph(5)),
                         60)
        self.assertEqual(hom_count(cycle_graph(4), complete_graph(3)), 18)


if __name__ == "__main__":
    unittest.main()
