from collections import defaultdict, deque


class Solution:
    def findAllRecipes(self, recipes, ingredients, supplies):
        available = set(supplies)
        dependents = defaultdict(list)
        remaining = {}

        for recipe, needed in zip(recipes, ingredients):
            remaining[recipe] = len(needed)

            for ingredient in needed:
                dependents[ingredient].append(recipe)

        queue = deque(supplies)
        result = []

        while queue:
            ingredient = queue.popleft()

            for recipe in dependents[ingredient]:
                remaining[recipe] -= 1

                if remaining[recipe] == 0:
                    result.append(recipe)
                    queue.append(recipe)

        return result


if __name__ == "__main__":
    solution = Solution()

    assert set(solution.findAllRecipes(
        ["bread"], [["yeast", "flour"]], ["yeast", "flour", "corn"]
    )) == {"bread"}

    assert set(solution.findAllRecipes(
        ["bread", "sandwich"],
        [["yeast", "flour"], ["bread", "meat"]],
        ["yeast", "flour", "meat"]
    )) == {"bread", "sandwich"}

    assert set(solution.findAllRecipes(
        ["bread", "sandwich", "burger"],
        [["yeast", "flour"], ["bread", "meat"], ["sandwich", "meat", "bread"]],
        ["yeast", "flour", "meat"]
    )) == {"bread", "sandwich", "burger"}

    # A recipe dependency cycle cannot be resolved without an initial supply.
    assert solution.findAllRecipes(
        ["a", "b"], [["b"], ["a"]], []
    ) == []

    print("All sample tests passed.")
