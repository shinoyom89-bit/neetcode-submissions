class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack=[]
        for a in asteroids:
            alive=True # assume the asteroids is alive
            while stack and stack[-1]>0 and a<0:
                if stack[-1]>abs(a):
                    alive=False
                    break
                elif stack[-1]==abs(a):
                    stack.pop()
                    alive=False
                    break
                elif stack[-1]<abs(a):
                    stack.pop()
            if alive:
                stack.append(a)
        return stack


        