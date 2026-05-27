from counter import Counter


def test_counter_starts_at_zero_by_default():
    counter = Counter()

    assert counter.value == 0


def test_counter_can_start_with_initial_value():
    counter = Counter(initial_value=10)

    assert counter.value == 10


def test_increment_increases_by_one_by_default():
    counter = Counter()

    assert counter.increment() == 1
    assert counter.value == 1


def test_increment_increases_by_custom_amount():
    counter = Counter()

    assert counter.increment(5) == 5
    assert counter.value == 5


def test_decrement_decreases_by_one_by_default():
    counter = Counter()

    assert counter.decrement() == -1
    assert counter.value == -1


def test_decrement_decreases_by_custom_amount():
    counter = Counter(initial_value=10)

    assert counter.decrement(3) == 7
    assert counter.value == 7


def test_reset_sets_value_to_zero():
    counter = Counter(initial_value=10)

    assert counter.reset() == 0
    assert counter.value == 0
