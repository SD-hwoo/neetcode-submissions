class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # DFS to detect cycle?
        # Then Add all the possible edges in? 
        # Take the last edge?

        adj = dict()
        for edge in edges:
            n1 = edge[0]
            n2 = edge[1]

            if n1 not in adj:
                adj[n1] = [n2]
            else:
                adj[n1].append(n2)
            if n2 not in adj:
                adj[n2] = [n1]
            else:
                adj[n2].append(n1)

        cycles = set()
        path = []

        def dfs(before, node):
            if before:
                if node in path:
                    # Cycle?
                    pos = len(path) - 1
                    pos2 = path.index(node)
                    cycles.add((min(before, node), max(before, node)))
                    while pos2 < pos:
                        cycles.add((min(path[pos2], path[pos2 + 1]), max(path[pos2], path[pos2 + 1])))
                        pos2 += 1
                    return
            path.append(node)
            for node2 in adj[node]:
                if node2 == before:
                    continue  
                if cycles:
                    break
                dfs(node, node2)
            path.pop()
        
        dfs(None, edges[0][0])
        latest = -1
        for i in range(len(edges) - 1, -1, -1):
            if tuple(edges[i]) in cycles:
                return edges[i]

