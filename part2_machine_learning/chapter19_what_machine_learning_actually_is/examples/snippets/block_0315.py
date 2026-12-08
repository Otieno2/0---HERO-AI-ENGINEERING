def memorised_score(hours, table={1: 35, 2: 45, 3: 48, 4: 62, 5: 68, 6: 79}):
    return table.get(hours, "no idea")
