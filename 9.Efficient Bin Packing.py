def bin_packing(items, capacity):

    # Step 1: Sort items in decreasing order
    items.sort(reverse=True)

    bins = []

    # Step 2: Place each item
    for item in items:

        placed = False

        # Try existing bins
        for i in range(len(bins)):

            if bins[i] + item <= capacity:
                bins[i] += item
                placed = True
                break

        # If item doesn't fit, create new bin
        if not placed:
            bins.append(item)

    return bins


items = [2, 5, 4, 7, 1, 3, 8]
capacity = 10

bins = bin_packing(items, capacity)

print("Number of bins:", len(bins))
print("Bin usage:", bins)