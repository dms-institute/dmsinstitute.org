"""NCC-3a. Two illustrative mechanisms with identical baseline outputs."""
from itertools import product


def outputs(signal, noise, monitor, shared):
    evidence = signal + noise
    choice = int(evidence > 0) if monitor or not shared else 0
    confidence = int(abs(evidence) > 1) if monitor else 0
    return choice, confidence


def compare(monitor, noise=(-1, 1)):
    trials = list(product((-2, 2), noise))
    shared = [outputs(s, n, monitor, True) for s, n in trials]
    separate = [outputs(s, n, monitor, False) for s, n in trials]
    print("monitor", monitor, "shared", shared, "separate", separate)
    print("disagreements", sum(a != b for a, b in zip(shared, separate)))
    return shared, separate


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        noise = tuple(map(int, sys.argv[1:]))
        for monitor in (True, False, True):
            compare(monitor, noise)
        sys.exit(0)
    baseline = compare(True)
    perturbed = compare(False)
    assert baseline[0] == baseline[1]
    assert sum(a != b for a,b in zip(*perturbed)) == 2
    assert all(c == 0 for model in perturbed for _,c in model)
    assert compare(True) == baseline
