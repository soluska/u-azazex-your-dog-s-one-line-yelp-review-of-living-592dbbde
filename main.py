"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

# Four stars: the complaints are real, but so are the fries.
line = "★★★★☆ Dinner is the same brown pebbles, walks cancel for rain, bathroom has no roof — but he shares his fries, warms my blanket, and apologizes when he steps on my paw. Renewing my lease."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
