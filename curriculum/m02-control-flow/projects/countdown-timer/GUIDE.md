# Countdown timer: step by step

Test as you go: `uv run pytest curriculum/m02-control-flow/projects/countdown-timer`

### Step 1 · `format_time`
`divmod` twice: `hours, rest = divmod(seconds, 3600)`, then `minutes, secs = divmod(rest, 60)`.
Pad with a format spec: `f"{hours:02}:{minutes:02}:{secs:02}"`.

### Step 2 · Count down
`range(seconds, 0, -1)` gives `seconds, ..., 1`. Print, then `sleep(1)`.

### Step 3 · Why `sleep` is a parameter
A test that really waits 3 seconds is slow, and one that waits 60 is unbearable. Passing the function in ("dependency injection") lets the test pass `lambda s: None`, or a fake that records the calls. Your `main()` just calls `countdown(n)`, so the default `time.sleep` is used.

<details><summary>Hint: the signature</summary>

```python
import time

def countdown(seconds, sleep=time.sleep):
    ...
```
</details>

### Step 4 · `main()`
`countdown(int(input("Seconds: ")))`. Try it in the browser with `5` in the stdin box and watch it tick.
