class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # 注意：这里必须是 <=，处理重复最小值的情况
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if not self.stack:
            return
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1] if self.stack else None

    def getMin(self) -> int:
        return self.min_stack[-1] if self.min_stack else None

if __name__ == "__main__":
    minStack = MinStack()
    
    print("\n=== 最小栈测试 ===")
    
    # 操作序列模拟
    minStack.push(-2)
    minStack.push(0)
    minStack.push(-3)
    
    res1 = minStack.getMin() # 返回 -3
    print(f"getMin(): {res1} (预期: -3) {'✅' if res1 == -3 else '❌'}")
    
    minStack.pop()
    
    res2 = minStack.top()  # 返回 0
    print(f"top(): {res2} (预期: 0) {'✅' if res2 == 0 else '❌'}")
    
    res3 = minStack.getMin() # 返回 -2
    print(f"getMin(): {res3} (预期: -2) {'✅' if res3 == -2 else '❌'}")