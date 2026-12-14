count = 1
total = 0

# BUG: The while header was missing a trailing colon (:), causing a SyntaxError; fixed by adding ':' at the end of the line.
# BUG: The condition 'count < 5' stopped the loop before adding 5 (producing 10 instead of 15) without an error; fixed by changing it to 'count <= 5'.
while count <= 5:
  total = total + count
  count = count + 1

# BUG: Concatenating a str ('"Sum of 1 to 5 is: "') and an int (total) with '+' raised a TypeError; fixed by converting total with str(total).
print("Sum of 1 to 5 is: " + str(total))
