# Awesome Slim middleware

Predict the order of middleware before and after a handler.

## Decision

In Slim, the last application middleware added wraps the others. Add timing after a cache to measure hits too. Reverse them to measure only misses if the cache short-circuits. Record entry and return around handle() and keep the response returned by withHeader().

## Reading path

1. [Read the stack diagram](https://www.slimframework.com/docs/v4/concepts/middleware.html)
2. [Check response immutability](https://www.slimframework.com/docs/v4/objects/response.html)
3. [Review the handler contract](https://www.php-fig.org/psr/psr-15/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def trace(stack, hit=False):
    if not stack:
        return ["handler"]
    name = stack[-1]
    if hit and name == "cache":
        return ["hit"]
    return [name + "+"] + trace(stack[:-1], hit) + [name + "-"]

assert trace(["cache","time"], True) == ["time+", "hit", "time-"]
assert trace(["time","cache"], True) == ["hit"]
assert trace([]) == ["handler"]
```

## Limitations

Only successful synchronous paths and a cache hit are represented. Exception handling can change the return path. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
