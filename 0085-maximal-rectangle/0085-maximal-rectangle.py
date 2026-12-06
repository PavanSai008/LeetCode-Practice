class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        n,m=len(matrix),len(matrix[0])
        psum=[[0]*m for _ in range(n)]
        for j in range(m):
            s=0
            for i in range(n):
                s+=int(matrix[i][j])
                if matrix[i][j]=='0':
                    s=0
                psum[i][j]=s
        def largestRect(arr):
            stack=[]
            max_a=0
            for i in range(len(arr)):
                start=i
                while stack and stack[-1][0]>arr[i]:
                    h,j=stack.pop()
                    w=i-j
                    max_a=max(max_a,h*w)
                    start=j
                stack.append((arr[i],start))
            while stack:
                h,j=stack.pop()
                w=len(arr)-j
                max_a=max(max_a,h*w)
            return max_a
        ans=0
        for x in psum:
            ans=max(ans,largestRect(x))
        return ans