# A small Mad Libs-style word game.

adjective = input("Enter an adjective: ").strip()
verb = input("Enter a verb ending in -ing: ").strip()
second_adjective = input("Enter another adjective: ").strip()

print("\nStory time!")
print(f"Today I visited a {adjective} garden.")
print(f"I was {verb} near the middle of the garden.")
print(f"Then I noticed a {second_adjective} sign at the main gate.")
