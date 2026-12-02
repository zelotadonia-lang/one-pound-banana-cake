# Writes the winning recipe to /output/entry.txt.
# Entry: "Brown Butter Banana Cake" for make.fun's One Pound, One Perfect Banana Cake bounty.
# Tournament winner (blind judge): C2, 908 characters.
# 1 lb = 454 g for each of flour, butter, sugar, eggs, very ripe bananas.
import os

ENTRY = "Brown Butter Banana Cake. 1 lb (454 g) each: plain flour, butter, dark brown sugar, eggs (8 large), very ripe bananas (4, black-spotted). Plus 1 tsp baking soda, 1/2 tsp salt, 1 tsp vanilla. Heat oven to 175C (350F). Line a 23x13 cm loaf tin. Melt butter in a pan on medium, swirl 4 minutes until it smells nutty and the milk solids turn amber, then cool 10 minutes. Whisk in sugar, then eggs one at a time, then vanilla. Mash bananas, fold in. Sift flour, soda and salt, fold until just mixed. Bake 60-65 minutes until a skewer comes out clean and the top is deep gold. Cool 15 minutes in the tin. Variations: fold in 80 g toasted pecans; add 2 tbsp bourbon with the eggs. Tips: brown butter gives a toffee smell no plain butter has, watch it, amber turns to burnt in seconds; black-spotted bananas mash sweet and keep the crumb moist; stop folding when the flour disappears, overmixing makes a tough crumb."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
