"""Negative controls on the stand-alone radial checker, run on the neighbouring source file."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

TARGET = Path(__file__).with_name("verify_radial_steps.py")
MUTANTS = (
    ("k * (k + 1)", "k * (k - 1)", "gap"),
    ("length = x + 3", "length = x + 4", "small lengths"),
    ("6 * (length - 1)", "5 * (length - 1)", "small lengths"),
    ("Q(13, 5) * length", "Q(12, 5) * length", "separation"),
    ("(2 * length + 1)", "(2 * length - 1)", "separation"),
    ("Q(13, 10) * length", "Q(12, 10) * length", "path_radius"),
    ("* length - 1\n", "* length + 1\n", "path_radius"),
    ("1 + y\n", "2 + y\n", "near_gain"),
    ("Q(20, 21) * rate", "Q(19, 21) * rate", "near_gain"),
    ("Q(1, 16) * gap", "Q(1, 15) * gap", "near_gain"),
    ("Q(13, 5) + x", "Q(13, 5) - x", "near_gain"),
    ("x**i * y**j", "x**j * y**i", "radius_slack"),
    ("value == form(x, y)", "value != form(x, y)", "radius_slack"),
    ("verify_table(form, changed)", "verify_table(form, rows)", "altered coefficient accepted"),
    ("range(m), range(n)", "range(1), range(n)", "altered coefficient accepted"),
    ("gap = triangular(j) - triangular(i)", "gap = triangular(j) + triangular(i)", "gap"),
    ("((j - i)**2 - 1)", "((j - i)**2 + 1)", "gap"),
    ("(i + j + 1)**2", "(i + j - 1)**2", "gap"),
    ("r * s * h", "r * h", "radial identity"),
    ("((r - u) - (s - v))", "((r - u) + (s - v))", "radial identity"),
    ("2 * (r - s) * (v - u)", "2 * (r - s) * (u - v)", "radial identity"),
    ("+ (v - u)**2", "- (v - u)**2", "radial identity"),
    ("Q(21, 20)", "Q(20, 21)", "moved radius"),
    ("3 * 15**2", "2 * 15**2", "circle chord"),
    ("Q(13, 10) / rho", "Q(13, 10) * rho", "budget equality"),
    ("39, Q(1, 2)", "39, Q(1, 3)", "budget equality"),
    ("== diameter * epsilon", "< diameter * epsilon", "budget equality"),
    ("- Q(1, 296)", "- Q(1, 295)", "radius"),
    ("(1 - rho) * diameter", "rho * diameter", "centre"),
    ("(0, 1), (0, 0)", "(0, 1), (0, 1)", "radius"),
    ("if old[p] >= diameter**2", "if old[p] > diameter**2", "diameter cover"),
    ("depth = [1, 1,", "depth = [1, 0,", "depths"),
    ("max(depth[b], depth[a] + 1)", "min(depth[b], depth[a] + 1)", "depths"),
    ("(1 + epsilon)**2", "(1 - epsilon)**2", "depths"),
    ("1 - step / radius", "1 + step / radius", "incident pair"),
    ("factor * a for a", "a for a", "step"),
    ("(x[1] - y[1])**2", "(x[1] + y[1])**2", "initial separation"),
    ("new == old[i, j]", "new < old[i, j]", "fixed pair"),
    ("1 < new < diameter**2", "2 < new < diameter**2", "incident pair"),
    ("checked += 1", "checked += 2", "pair count"),
)


def run(source):
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(source, TARGET.name, "exec"), {"__name__": "__main__"})
    return output.getvalue()


def main():
    source = TARGET.read_text(encoding="utf-8")
    expected = ("Exact identities passed. Rejected 30 coefficient mutations.\n"
                "Checked 112 pair instances across four tie orders at equality.\n")
    if run(source) != expected:
        raise ValueError("control failed")
    if len(set(MUTANTS)) != len(MUTANTS):
        raise ValueError("duplicate mutant")
    for no, (before, after, reason) in enumerate(MUTANTS, 1):
        if source.count(before) != 1:
            raise ValueError(("ambiguous replacement", before, source.count(before)))
        try:
            run(source.replace(before, after))
        except ValueError as err:
            if str(err) != reason:
                raise ValueError(("wrong failure", before, reason, str(err))) from err
            print(f"{no:02d} detected by {reason}")
        else:
            raise ValueError(("survived", no, before))
    print(f"Rejected source mutations {len(MUTANTS)}/{len(MUTANTS)}")


if __name__ == "__main__":
    main()
