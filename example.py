def trace(stack, hit=False):
    if not stack:
        return ["handler"]
    name = stack[-1]
    if hit and name == "cache":
        return ["hit"]
    return [name + "+"] + trace(stack[:-1], hit) + [name + "-"]


if __name__ == "__main__":
    assert trace(["cache","time"], True) == ["time+", "hit", "time-"]
    assert trace(["time","cache"], True) == ["hit"]
    assert trace([]) == ["handler"]
    print("All examples passed")
