class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # No cycles
        # Connected
        # DFS?
        if not edges:
            return True

        seen = set()
        cycle = False

        traverse = dict()
        for edge in edges:
            to = edge[0]
            fro = edge[1]

            if to not in traverse:
                traverse[to] = [fro]
            else:
               traverse[to].append(fro)
            if fro not in traverse:
                traverse[fro] = [to]
            else:
                traverse[fro].append(to)

        def dfs(prev, curr):
            nonlocal cycle
            if curr in seen:
                cycle = True
            if cycle:
                return
            seen.add(curr)
            for next_node in traverse.get(curr, []):
                if next_node == prev:
                    continue
                dfs(curr, next_node)
        
        dfs(None, edges[0][0])

        if cycle:
            return False
        return len(seen) == n