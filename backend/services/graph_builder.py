from pymongo import MongoClient


def build_knowledge_graph():
    client = MongoClient("mongodb://localhost:27017")
    db = client["dietraai"]

    recipes = list(db["recipes"].find({}))
    ingredients = {
        ing["_id"]: ing
        for ing in db["ingredients"].find({})
    }

    nodes = {}
    edges = []

    # -------------------------
    # Helper functions
    # -------------------------
    def add_node(node_id, node_type, name):
        if node_id not in nodes:
            nodes[node_id] = {
                "id": node_id,
                "type": node_type,
                "name": name
            }

    def add_edge(from_id, to_id, relation):
        edges.append({
            "from": from_id,
            "to": to_id,
            "relation": relation
        })

    # -------------------------
    # Build graph
    # -------------------------
    for recipe in recipes:
        recipe_node_id = f"recipe_{recipe['_id']}"
        add_node(recipe_node_id, "Recipe", recipe["name"])

        for item in recipe.get("ingredients", []):
            ingredient_id = item["ingredient_id"]
            ingredient = ingredients.get(ingredient_id)

            if not ingredient:
                continue

            ingredient_node_id = f"ingredient_{ingredient_id}"
            add_node(
                ingredient_node_id,
                "Ingredient",
                ingredient["name"]
            )

            add_edge(
                recipe_node_id,
                ingredient_node_id,
                "uses"
            )

            # Nutrients
            if ingredient.get("protein_per_unit", 0) > 0:
                add_node("nutrient_protein", "Nutrient", "Protein")
                add_edge(
                    ingredient_node_id,
                    "nutrient_protein",
                    "provides"
                )

            if ingredient.get("calories_per_unit", 0) > 0:
                add_node("nutrient_calories", "Nutrient", "Calories")
                add_edge(
                    ingredient_node_id,
                    "nutrient_calories",
                    "provides"

                )

                # -------------------------
                # Nutrient → Benefits
                # -------------------------
                protein_benefits = [
                    "Muscle maintenance",
                    "Satiety",
                    "Metabolism support"
                ]

                if ingredient.get("protein_per_unit", 0) > 0:
                    add_node("nutrient_protein", "Nutrient", "Protein")

                    for benefit in protein_benefits:
                        benefit_id = f"benefit_{benefit.lower().replace(' ', '_')}"
                        add_node(benefit_id, "Benefit", benefit)
                        add_edge("nutrient_protein", benefit_id, "supports"

                )


    return {
        "nodes": list(nodes.values()),
        "edges": edges
    }
