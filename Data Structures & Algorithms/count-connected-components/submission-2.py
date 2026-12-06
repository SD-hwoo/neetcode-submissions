class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Create adjacency dict
        # For each node, run dfs
        # Keep track of what's seen, and skip

        seen = set()
        adj = dict()
        count = 0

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

        def dfs(node):
            if node in seen:
                return
            seen.add(node)
            for node2 in adj.get(node, []):
                dfs(node2)

        def dfs(start):
            stack = []
            stack.append(start)

            while stack:
                node = stack.pop()
                seen.add(node)
                for neighbor in adj.get(node, []):
                    if neighbor not in seen:
                        stack.append(neighbor)


        for node in range(n):
            if node in seen:
                continue
            dfs(node)
            count += 1

        return count
            
            