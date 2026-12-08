tags_a = {"python", "ml", "api"}
tags_b = {"ml", "docker", "api"}

print(tags_a & tags_b)     # {'ml', 'api'}   intersection
print(tags_a | tags_b)     # all of them     union
print(tags_a - tags_b)     # {'python'}      difference
print("ml" in tags_a)      # True            fast membership
