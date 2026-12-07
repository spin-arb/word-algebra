from sturm import *
SLOPES = {
    "(sqrt5-1)/2": from_cf([0], [1]),
    "(3-sqrt5)/2": from_cf([0, 2], [1]),
    "(sqrt3-1)/2": from_cf([0], [2, 1]),
    "sqrt2-1": from_cf([0], [2]),
    "(sqrt13-3)/2": from_cf([0], [3]),
    "[0;1,4,overline(1,2)]": from_cf([0, 1, 4], [1, 2]),
    "[0;5,overline(2,1,3)]": from_cf([0, 5], [2, 1, 3]),
}
