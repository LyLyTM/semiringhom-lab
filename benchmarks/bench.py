"""Benchmark / census tables for semiringhom-lab (exact arithmetic).

Run:  python3 -m benchmarks.bench
"""

import time
from fractions import Fraction

from semiringhom.core import (
    all_patterns, collision_groups, collision_stats, complete_bipartite,
    complete_graph, complete_patterns, connected_patterns, cycle_graph,
    cycle_patterns, degrees, disjoint_union, hom_count, iso_classes,
    path_patterns, recovered_invariants, signature, star_patterns,
    tree_patterns, true_invariants, view_boolean, view_cap, view_identity,
    view_mod,
)

PAT4 = all_patterns(4)
T4 = list(iso_classes(4))
T5 = list(iso_classes(5))


def table1():
    print("== 1. Census: signature classes / colliding pairs, patterns <=4 ==")
    views = [("N", view_identity), ("Boolean", view_boolean),
             ("cap2", view_cap(2)), ("cap3", view_cap(3)),
             ("cap8", view_cap(8)), ("mod2", view_mod(2)),
             ("mod3", view_mod(3)), ("mod5", view_mod(5)),
             ("mod7", view_mod(7))]
    for name, targets in (("n=4 (11 classes, 55 pairs)", T4),
                          ("n=5 (34 classes, 561 pairs)", T5)):
        print(name)
        for vname, view in views:
            print(f"  {vname:8s} {collision_stats(targets, PAT4, view)}")


def table2():
    print("== 2. Cap sweep k=1..40, targets n=5, patterns <=4 ==")
    row = []
    for k in range(1, 41):
        classes, pairs, _ = collision_stats(T5, PAT4, view_cap(k))
        row.append(f"k={k}:{classes}/{pairs}")
    print("  " + " ".join(row))


def table3():
    print("== 3. Pattern families, targets n=5 (34 classes, 561 pairs) ==")
    fams = [("stars<=6 (treedepth<=2)", star_patterns(6)),
            ("paths<=6", path_patterns(6)),
            ("trees<=5", tree_patterns(5)),
            ("complete<=5", complete_patterns(5)),
            ("cycles3-6", cycle_patterns(6)),
            ("connected<=4", connected_patterns(4)),
            ("all<=4", PAT4),
            ("all<=5", all_patterns(5))]
    for name, pats in fams:
        print(f"  {name:28s} |F|={len(pats):2d} "
              f"N={collision_stats(T5, pats)} "
              f"Bool={collision_stats(T5, pats, view_boolean)} "
              f"cap3={collision_stats(T5, pats, view_cap(3))}")


def table4():
    print("== 4. Pattern size growth, targets n=5 ==")
    for max_n in range(1, 6):
        pats = all_patterns(max_n)
        print(f"  patterns<={max_n} |F|={len(pats):2d} "
              f"N={collision_stats(T5, pats)} "
              f"Bool={collision_stats(T5, pats, view_boolean)}")


def table5():
    print("== 5. C6 vs 2K3: tree-blind, cycle-seeing ==")
    c6, two_k3 = cycle_graph(6), disjoint_union(complete_graph(3),
                                                complete_graph(3))
    for name, pats in [("stars<=6", star_patterns(6)),
                       ("paths<=6", path_patterns(6)),
                       ("trees<=5", tree_patterns(5)),
                       ("complete<=5", complete_patterns(5)),
                       ("cycles3-6", cycle_patterns(6))]:
        a = signature(c6, pats)
        b = signature(two_k3, pats)
        print(f"  {name:12s} equal={a == b} C6={a} 2K3={b}")


def table6():
    print("== 6. One weighted vertex breaks tree-blindness (C6 vs 2K3) ==")
    c6, two_k3 = cycle_graph(6), disjoint_union(complete_graph(3),
                                                complete_graph(3))
    pats = tree_patterns(5)
    for w in [(1,) * 6, (2, 1, 1, 1, 1, 1), (Fraction(3, 2), 1, 1, 1, 1, 1),
              (2, 2, 2, 1, 1, 1)]:
        w = tuple(Fraction(x) for x in w)
        a = signature(c6, pats, vertex_weights=w)
        b = signature(two_k3, pats, vertex_weights=w)
        diff = sum(1 for x, y in zip(a, b) if x != y)
        print(f"  w={tuple(str(x) for x in w)} diff_trees={diff}/{len(pats)} C6={a} 2K3={b}")


def table7():
    print("== 7. Star collisions at n=5 are exactly equal degree sequences ==")
    groups = collision_groups(T5, star_patterns(6))
    for v in groups:
        print(f"  pair {v}: degrees {[degrees(*T5[i]) for i in v]} "
              f"edges {[len(T5[i][1]) for i in v]}")
    by_deg = {}
    for i, g in enumerate(T5):
        by_deg.setdefault(degrees(*g), []).append(i)
    same_deg_pairs = sum(len(v) * (len(v) - 1) // 2
                         for v in by_deg.values())
    print(f"  same-degree-sequence pairs={same_deg_pairs} "
          f"star colliding pairs={sum(len(v)*(len(v)-1)//2 for v in groups)}")


def table8():
    print("== 8. Negative weights cancel (outside semirings) ==")
    k2 = complete_graph(2)
    for w in [(1, 1), (1, -1), (2, -1), (1, -2)]:
        w = tuple(Fraction(x) for x in w)
        print(f"  K2 w={w} stars={[hom_count(p, k2, w) for p in star_patterns(6)]}")
    p3 = (3, ((0, 1), (1, 2)))
    w = (Fraction(1), Fraction(-1), Fraction(1))
    print(f"  P3 w=(1,-1,1) stars={[hom_count(p, p3, w) for p in star_patterns(6)]}")


def table9():
    print("== 9. Blow-up K_{t,t} and cap saturation ==")
    for t in range(1, 6):
        g = complete_bipartite(t, t)
        print(f"  t={t} paths={[hom_count(p, g) for p in path_patterns(6)]} "
              f"cap8={[min(8, hom_count(p, g)) for p in path_patterns(6)]}")
    g = complete_graph(3)
    gg = disjoint_union(g, g)
    print(f"  hom(C3,K3)={hom_count(cycle_graph(3), g)} "
          f"hom(C3,2K3)={hom_count(cycle_graph(3), gg)} "
          f"hom(2K1,K3)={hom_count((2, ()), g)} "
          f"hom(2K1,2K3)={hom_count((2, ()), gg)}")


def table10():
    print("== 10. Invariant recovery + monotonicity census ==")
    bad = sum(1 for g in T4 + T5
              if recovered_invariants(g) != true_invariants(g))
    print(f"  recovered (n,m,sum d^2,triangles) mismatches: {bad}/45")
    # weaker views never distinguish a pair that N identifies, and
    # disconnected patterns add nothing over connected ones (census)
    for name, view in [("Boolean", view_boolean), ("cap3", view_cap(3)),
                       ("cap8", view_cap(8)), ("mod3", view_mod(3))]:
        a = collision_stats(T5, connected_patterns(4), view)
        b = collision_stats(T5, PAT4, view)
        print(f"  {name}: connected<=4 {a} vs all<=4 {b} equal={a == b}")


def main():
    start = time.time()
    for fn in (table1, table2, table3, table4, table5, table6, table7,
               table8, table9, table10):
        fn()
    print(f"total {time.time() - start:.1f}s")


if __name__ == "__main__":
    main()
