marks = [78, 91, 64, 88]

print(marks[0])        # 78      first
print(marks[-1])       # 88      last
print(marks[1:3])      # [91, 64]  slice: start inclusive, stop exclusive
print(len(marks))      # 4
print(91 in marks)     # True

marks.append(95)            # add to the end
marks.insert(1, 70)         # insert at index 1
marks.remove(64)            # remove the first occurrence of the VALUE 64
last = marks.pop()          # remove and return the last item
marks.sort()                # sorts IN PLACE, ascending
marks.sort(reverse=True)    # descending
print(marks)                # [91, 88, 78, 70]  <- 95 was popped, 64 removed
