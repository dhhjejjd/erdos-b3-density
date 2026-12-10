from itertools import combinations

from verify import is_b3


def check_columns(points):
    total = 0
    for m in range(6):
        height = 2**m
        tags = [a for a in points if a <= height]
        images = []
        pairs = 0
        for b, c in combinations(points, 2):
            if b <= height or c - b >= height:
                continue
            n = b.bit_length() - 1
            if b == 2**n:
                continue
            k = n - m
            assert k >= 0 and 2**(m+k) < b < 2**(m+k+1)
            pairs += 1
            images.extend(a + c - b for a in tags)
        assert len(set(images)) == len(tags) * pairs <= 2 * height
        assert all(0 < image < 2 * height for image in images)
        total += len(images)
    return total


if __name__ == "__main__":
    count = 0
    images = 0
    for size in range(16):
        for points in combinations(range(1, 16), size):
            if is_b3(points):
                count += 1
                images += check_columns(points)
    assert images > 0
    print(f"Verified columns on {count} B3 sets, with {images} tagged images.")
