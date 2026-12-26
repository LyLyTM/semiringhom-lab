"""Exact homomorphism-count signatures over counting and weaker semirings.

A graph is a pair ``(n, edges)`` with ``edges`` a tuple of ``(i, j)``,
``i < j``, simple and loopless.  For a pattern ``F`` and a target ``G``

    hom(F, G) = #{f : V(F) -> V(G) : uv in E(F) => f(u)f(v) in E(G)}

counted exactly (``int`` / ``Fraction``).  A *semiring view* applies a
map to every count before comparing targets: the identity (the natural
numbers, which can count), the Boolean view ``x -> x > 0``, the capped
views ``x -> min(k, x)`` and the modular views ``x -> x mod p``.  The
Boolean and capped views are semiring homomorphisms out of ``N`` (the
capped semiring has ``a (+) b = min(k, a+b)``,
``a (*) b = min(k, a*b)``), so equality of signatures in ``N`` implies
equality in every weaker view; the converse fails, and this lab
measures how badly, by census over all isomorphism classes of graphs
on at most five vertices plus named regular/weighted examples.

Weighted targets carry a vertex weight ``w[v]`` (``Fraction``); the
weighted count of a map is the product of the weights of its image
vertices.  Negative weights leave the semiring world and can cancel.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product


# ---------------------------------------------------------------- graphs

def pairs_of(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n))


def edges_of_mask(n, mask):
    return tuple(p for k, p in enumerate(pairs_of(n)) if mask >> k & 1)


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def degrees(n, edges):
    return tuple(sorted(len(a) for a in adjacency(n, edges)))


def connected(n, edges):
    if n <= 1:
        return True
    adj = adjacency(n, edges)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def canonical_mask(n, edges):
    index = {p: k for k, p in enumerate(pairs_of(n))}
    best = None
    for perm in permutations(range(n)):
        mask = 0
        for i, j in edges:
            u, v = sorted((perm[i], perm[j]))
            mask |= 1 << index[(u, v)]
        if best is None or mask < best:
            best = mask
    return best


@lru_cache(maxsize=None)
def iso_classes(n):
    """All isomorphism classes of simple graphs on n labelled-up-to-iso
    vertices, as ``(n, edges)`` with edges in canonical labelling."""
    seen = {}
    for mask in range(1 << len(pairs_of(n))):
        edges = edges_of_mask(n, mask)
        canon = canonical_mask(n, edges)
        if canon not in seen:
            seen[canon] = (n, edges_of_mask(n, canon))
    return tuple(seen[c] for c in sorted(seen))


def cycle_graph(n):
    return n, tuple(sorted(tuple(sorted((i, (i + 1) % n))) for i in range(n)))


def path_graph(n):
    return n, tuple((i, i + 1) for i in range(n - 1))


def star_graph(n):
    return n, tuple((0, i) for i in range(1, n))


def complete_graph(n):
    return n, pairs_of(n)


def complete_bipartite(a, b):
    return a + b, tuple((i, a + j) for i in range(a) for j in range(b))


def disjoint_union(g, h):
    (n, e), (m, f) = g, h
    return n + m, tuple(sorted(e + tuple((i + n, j + n) for i, j in f)))


# ------------------------------------------------------- homomorphism counts

def hom_count(pattern, target, vertex_weights=None):
    """Exact (weighted) homomorphism count hom(pattern, target)."""
    pn, pe = pattern
    gn, ge = target
    adj = adjacency(gn, ge)
    total = Fraction(0) if vertex_weights is not None else 0
    for f in product(range(gn), repeat=pn):
        if all(f[j] in adj[f[i]] for i, j in pe):
            if vertex_weights is None:
                total += 1
            else:
                w = Fraction(1)
                for v in f:
                    w *= vertex_weights[v]
                total += w
    return total


# ------------------------------------------------------------- semiring views

def view_identity(x):
    return x


def view_boolean(x):
    return int(x > 0)


def view_cap(k):
    return lambda x: min(k, x)


def view_mod(p):
    return lambda x: x % p


# ------------------------------------------------------------ pattern families

def all_patterns(max_n):
    return tuple(g for n in range(1, max_n + 1) for g in iso_classes(n))


def connected_patterns(max_n):
    return tuple(g for g in all_patterns(max_n) if connected(*g))


def tree_patterns(max_n):
    return tuple(g for g in connected_patterns(max_n)
                 if len(g[1]) == g[0] - 1)


def path_patterns(max_n):
    return tuple(path_graph(n) for n in range(1, max_n + 1))


def star_patterns(max_n):
    return tuple(star_graph(n) for n in range(1, max_n + 1))


def complete_patterns(max_n):
    return tuple(complete_graph(n) for n in range(1, max_n + 1))


def cycle_patterns(max_n):
    return tuple(cycle_graph(n) for n in range(3, max_n + 1))


# ---------------------------------------------------------------- signatures

def signature(target, patterns, view=view_identity, vertex_weights=None):
    return tuple(view(hom_count(p, target, vertex_weights))
                 for p in patterns)


def collision_stats(targets, patterns, view=view_identity,
                    weights_list=None):
    """(number of signature classes, colliding pairs, largest class)."""
    groups = defaultdict(list)
    for i, g in enumerate(targets):
        w = weights_list[i] if weights_list else None
        groups[signature(g, patterns, view, w)].append(i)
    pairs = sum(len(v) * (len(v) - 1) // 2 for v in groups.values())
    return len(groups), pairs, max(len(v) for v in groups.values())


def collision_groups(targets, patterns, view=view_identity):
    groups = defaultdict(list)
    for i, g in enumerate(targets):
        groups[signature(g, patterns, view)].append(i)
    return [v for v in groups.values() if len(v) > 1]


# ------------------------------------------------------------- invariant recovery

def recovered_invariants(target):
    """Read (n, m, sum d^2, #triangles) off four homomorphism counts.

    hom(K1) = n, hom(K2) = 2m, hom(star K1,2) = sum_v d(v)^2,
    hom(K3) = 6 * #triangles.  Exact integer division throughout.
    """
    n = hom_count(complete_graph(1), target)
    m2 = hom_count(complete_graph(2), target)
    d2 = hom_count(star_graph(3), target)
    k3 = hom_count(complete_graph(3), target)
    assert m2 % 2 == 0 and k3 % 6 == 0
    return n, m2 // 2, d2, k3 // 6


def true_invariants(target):
    n, edges = target
    adj = adjacency(n, edges)
    triangles = sum(1 for i, j, k in
                    ((i, j, k) for i in range(n)
                     for j in range(i + 1, n) for k in range(j + 1, n))
                    if j in adj[i] and k in adj[i] and k in adj[j])
    return n, len(edges), sum(d * d for d in degrees(n, edges)), triangles
