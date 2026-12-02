class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Dictionary to track having what courses give you access to other courses
        required = dict()
        can_take = dict()
        if not prerequisites:
            return True

        for courses in prerequisites:
            req = courses[0]
            have = courses[1]
            if req not in required:
                required[req] = 0
            required[req] += 1
            if have not in can_take:
                can_take[have] = []
            can_take[have].append(req)
        
        # So a course with no prereq is not going to be in the required
        taken = set()
        starting_points = []
        for num in range(numCourses):
            if num not in required:
                starting_points.append(num)

        if not starting_points:
            return False
        
        def dfs(point):
            nonlocal taken
            if point in taken:
                return
            taken.add(point)
            if point in can_take:
                for nex in can_take[point]:
                    if nex in required:
                        required[nex] -= 1
                        if required[nex] == 0:
                            dfs(nex)

        for point in starting_points:
            dfs(point)
        
        for course in required:
            if required[course] > 0:
                return False

        return True


