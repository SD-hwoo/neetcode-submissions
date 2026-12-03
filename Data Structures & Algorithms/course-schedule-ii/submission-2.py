class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Probably start similarly with dict for required courses and can_take?\

        if not prerequisites:
            return [i for i in range(numCourses)]

        can_take = dict()
        required = dict()

        for course in prerequisites:
            req = course[0]
            pre = course[1]

            if pre not in can_take:
                can_take[pre] = [req]
            else:
                can_take[pre].append(req)

            if req not in required:
                required[req] = 1
            else:
                required[req] += 1
            
        results = []

        entries = []
        for course in range(numCourses):
            if course not in required:
                entries.append(course)
        
        if not entries:
            return []

        while entries:
            current = entries.pop()
            results.append(current)

            for next_course in can_take.get(current, []):
                required[next_course] -= 1
                if required[next_course] == 0:
                    entries.append(next_course)

        # def dfs(node):
        #     results.append(node)

        #     if node in can_take:
        #         for next_node in can_take[node]:
        #             required[next_node] -= 1
        #             if required[next_node] == 0:
        #                 dfs(next_node)
        
        # for course in entries:
        #     dfs(course)
        
        return results if len(results) == numCourses else []


        

        
