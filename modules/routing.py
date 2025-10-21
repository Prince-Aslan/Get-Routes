import pandas as pd
import networkx as nx
from scipy.spatial import distance_matrix
from itertools import permutations

def compute_distance_matrix(points):
    """Compute pairwise distances between all points."""
    return pd.DataFrame(distance_matrix(points, points))

def solve_tsp_brute_force(distance_df):
    """Solve small TSP by brute force (for up to ~10 locations)."""
    nodes = list(range(len(distance_df)))
    best_route, min_distance = None, float("inf")
    
    for perm in permutations(nodes[1:]):  # fix start at node 0
        route = [0] + list(perm)
        dist = sum(distance_df.iloc[route[i], route[i+1]] for i in range(len(route)-1))
        if dist < min_distance:
            best_route, min_distance = route, dist
    return best_route, min_distance

def get_optimized_route(coords):
    """Compute optimized route visiting all coordinates (start fixed)."""
    dist_df = compute_distance_matrix(coords)
    route, dist = solve_tsp_brute_force(dist_df)
    return route, dist
