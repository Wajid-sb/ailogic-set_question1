from itertools import permutations
def all_permutations(s):
    perms = [''.join(p) for p in permutations(s)]
    return perms

# Example usage:
input_string = "abc"
result = all_permutations(input_string)
print(result)