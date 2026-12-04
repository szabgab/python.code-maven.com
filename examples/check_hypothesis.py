from hypothesis import given, settings, strategies as st

count = 0

@given(x=st.integers(1, 1000), y=st.integers(1, 3))
@settings(max_examples=200)
def test_hypothesis(x, y):
    #print(f"x:{x}")
    global count
    count += 1


def teardown_module():
    print(f"count: {count}")



