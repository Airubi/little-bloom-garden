import random
import time

print("=========================================")
print("      🌿 Welcome to Flora & Fauna 🦋      ")
print("       Explore. Observe. Discover.       ")
print("=========================================")

researcher_name = input("\nEnter researcher name: ").strip()

# ฐานข้อมูลสิ่งมีชีวิตแบ่งตามโซนระบบนิเวศ (Zones) และระดับความหายาก (Rarity)
world_zones = {
    "1": {
        "zone_name": "Tropical Rainforest 🌳",
        "species": [
            {
                "name": "Rafflesia (Corpse Flower) 🌺",
                "type": "Flora",
                "scientific": "Rafflesia kerrii",
                "rarity": "Rare",
                "points": 30,
                "note": "Holoparasitic plant producing massive flowers that emit odor to attract carrion flies."
            },
            {
                "name": "Giant Honey Bee 🐝",
                "type": "Fauna",
                "scientific": "Apis dorsata",
                "rarity": "Common",
                "points": 10,
                "note": "Keystone pollinator building large open-air combs high up in forest canopy trees."
            },
            {
                "name": "Atlas Moth 🦋",
                "type": "Fauna",
                "scientific": "Attacus atlas",
                "rarity": "Uncommon",
                "points": 20,
                "note": "One of the largest saturniid moths; wing tips resemble snake heads to deter predators."
            }
        ]
    },
    "2": {
        "zone_name": "Peat Swamp & Heath Forest 🪴",
        "species": [
            {
                "name": "Nepenthes (Pitcher Plant) 🪴",
                "type": "Flora",
                "scientific": "Nepenthes mirabilis",
                "rarity": "Uncommon",
                "points": 20,
                "note": "Carnivorous plant using modified pitfall traps to capture insects in nutrient-poor soil."
            },
            {
                "name": "Stag Beetle 🪲",
                "type": "Fauna",
                "scientific": "Lucanus sp.",
                "rarity": "Common",
                "points": 10,
                "note": "Saproxylic beetle whose larvae decompose deadwood, recycling nutrients back to soil."
            },
            {
                "name": "Sundew (Drosera) 🌱",
                "type": "Flora",
                "scientific": "Drosera burmannii",
                "rarity": "Rare",
                "points": 30,
                "note": "Small carnivorous rosette plant using sticky glandular tentacles to trap tiny arthropods."
            }
        ]
    },
    "3": {
        "zone_name": "Canopy & Epiphyte Ridge 🪻",
        "species": [
            {
                "name": "Wild Orchid 🪻",
                "type": "Flora",
                "scientific": "Dendrobium sp.",
                "rarity": "Common",
                "points": 10,
                "note": "Epiphytic orchid growing on tree bark without harming its host, pollinated by bees."
            },
            {
                "name": "Blue-banded Bee 🐝",
                "type": "Fauna",
                "scientific": "Amegilla cingulata",
                "rarity": "Uncommon",
                "points": 20,
                "note": "Solitary bee capable of buzz pollination, vibrating flowers to release tightly held pollen."
            },
            {
                "name": "Jewel Beetle 🪲",
                "type": "Fauna",
                "scientific": "Sternocera aequisignata",
                "rarity": "Rare",
                "points": 30,
                "note": "Wood-boring beetle famous for its metallic iridescent elytra."
            }
        ]
    }
}

# นับจำนวนสิ่งมีชีวิตทั้งหมดในเกม
total_species_count = sum(len(zone["species"]) for zone in world_zones.values())
field_journal = []
research_points = 0

print(f"\nWelcome to the field station, Researcher {researcher_name}! 🎒")

while True:
    print("\n-----------------------------------------")
    print(f"🧭 Field Station Menu | ⭐ RP: {research_points} | 📓 Discovered: {len(field_journal)}/{total_species_count}")
    print("1. Choose a habitat zone to explore")
    print("2. Open Field Journal")
    print("3. End expedition & exit")
    print("-----------------------------------------")

    menu_choice = input("Select an action (1-3): ").strip()

    if menu_choice == "1":
        print("\n🗺️ Select Habitat Zone:")
        for key, zone in world_zones.items():
            print(f"{key}. {zone['zone_name']}")

        zone_choice = input("\nEnter zone number (1-3): ").strip()

        if zone_choice in world_zones:
            selected_zone = world_zones[zone_choice]
            print(f"\n🥾 Entering {selected_zone['zone_name']}...")
            time.sleep(0.8)
            print("👀 Scanning the surroundings...")
            time.sleep(0.8)

            # สุ่มพบสิ่งมีชีวิตตามน้ำหนักความหายาก (Common เจอง่ายกว่า Rare)
            species_pool = selected_zone["species"]
            weights = [50 if sp["rarity"] == "Common" else 35 if sp["rarity"] == "Uncommon" else 15 for sp in species_pool]
            encounter = random.choices(species_pool, weights=weights, k=1)[0]

            print("\n=========================================")
            print(f"✨ You encountered: {encounter['name']} [{encounter['type']}]")
            print(f"🏷️ Rarity: {encounter['rarity']} (+{encounter['points']} RP)")
            print(f"🧬 Scientific Name: {encounter['scientific']}")
            print(f"📖 Field Note: {encounter['note']}")
            print("=========================================")

            record = input("Record this specimen in your Field Journal? (y/n): ").strip().lower()

            if record == "y":
                already_saved = any(entry["name"] == encounter["name"] for entry in field_journal)
                if already_saved:
                    print(f"📌 {encounter['name']} is already in your journal! (+2 RP for follow-up observation)")
                    research_points += 2
                else:
                    field_journal.append(encounter)
                    research_points += encounter["points"]
                    print(f"📓 New discovery! Saved {encounter['name']} (+{encounter['points']} RP)!")
            elif record == "n":
                print("🍃 You left the specimen undisturbed in its habitat.")
            else:
                print("⚠️ Invalid input. Returning to station menu.")
        else:
            print("❌ Invalid zone number.")

    elif menu_choice == "2":
        print("\n=========================================")
        print(f"📓 {researcher_name}'s Field Journal ({len(field_journal)}/{total_species_count} discovered)")
        print("=========================================")
        if len(field_journal) > 0:
            for idx, entry in enumerate(field_journal, start=1):
                print(f"{idx}. {entry['name']} [{entry['type']}] — {entry['scientific']} ({entry['rarity']})")
        else:
            print("(No specimens recorded yet. Choose option 1 to explore!)")

    elif menu_choice == "3":
        print(f"\n👋 Expedition complete! Great work today, Researcher {researcher_name}.")
        print(f"📊 Final Score: {research_points} RP | Species Discovered: {len(field_journal)}/{total_species_count} 🌿")
        break

    else:
        print("⚠️ Please select 1, 2, or 3.")
