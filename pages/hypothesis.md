---
title: Using Hypothesis
timestamp: 2026-12-04T14:30:01
author: szabgab
published: true
description:
tags:
    - Testing
---


Using the `@given` decorator Hypothesis will generate values in the given range. By defaul it will the function up to a 100 times.
This can be changed by adding `@settings(max_examples=200)`.


{% include file="examples/check_hypothesis.py" %}


To run the example first install the required modules:

```
pip install hypothesis pytest
```

Then run `pytest` with the `-s` flag:

```
pytest -s examples/check_hypothesis.py
```


See [the documentation of the settings](https://hypothesis.readthedocs.io/en/latest/reference/api.html#hypothesis.settings)

See the [presentation about Hypothesis](https://python.code-maven.com/testing-invariants-not-just-examples-property-based-testing-with-hypothesis)

