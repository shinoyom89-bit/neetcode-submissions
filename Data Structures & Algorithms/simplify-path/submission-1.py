class Solution:
    def simplifyPath(self, path: str) -> str:
        for_count=0
        make_str=""
        stack=[]
        for c in path:
            if c=="/":
                if for_count==1:
                    pass
                elif for_count==2:
                    stack.pop() if stack else None
                elif for_count>=3:
                    stack.append("."*for_count)
                elif make_str:
                    stack.append(make_str)
                make_str=""
                for_count=0
            else:
                if c=="." and not make_str:
                    for_count+=1
                else: # ab koi dot nahi char aya to jitne dot the add them first then char
                    make_str+="."*for_count+c
                    for_count=0
        if for_count==1:
            pass
        elif for_count==2:
            stack.pop()
        elif for_count>=3:
            stack.append("."*for_count)
        elif make_str:
            stack.append(make_str) 
        
        return "/"+"/".join(stack)

                    