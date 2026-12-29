from BaseClasses import CollectionState, ItemClassification

from .bases import MinaTestBase
from ..constants import ITEMS_OFFSET_SIDEARMS
from ..data.items import Sidearms, ShuffledSidearms, movement_sidearms
from ..data.rules.state_rules import sidearm_rules

SHUFFLED = {sidearm.value for sidearm in ShuffledSidearms}


class TestSidearmShuffleOff(MinaTestBase):
    def test_no_shuffled_sidearms(self):
        items = {item.name for item in self.multiworld.itempool + self.multiworld.precollected_items[self.player]}
        self.assertFalse(items & SHUFFLED)
        self.assertEqual(self.world.fill_slot_data()["sidearm_shuffle"], 0)

    def test_sidearms_need_no_item(self):
        state = self.multiworld.get_all_state()
        for shortcut in sidearm_rules:
            self.assertTrue(state.has(shortcut.type.value, self.player), shortcut.type.value)


class TestSidearmShuffleOn(MinaTestBase):
    options = {"sidearm_shuffle": True}

    def test_ids_follow_the_game(self):
        for sidearm in ShuffledSidearms:
            self.assertEqual(sidearm.item_id - ITEMS_OFFSET_SIDEARMS, Sidearms[sidearm.name].item_id - 21)
        self.assertEqual({s.name for s in Sidearms} - {s.name for s in ShuffledSidearms}, {"FISHING_ROD"})

    def test_slot_data(self):
        self.assertEqual(self.world.fill_slot_data()["sidearm_shuffle"], 1)

    def test_item_alone_does_not_give_the_sidearm(self):
        state = CollectionState(self.multiworld)
        for sidearm in ShuffledSidearms:
            state.collect(self.world.create_item(sidearm.value), prevent_sweep=True)
            self.assertFalse(state.has(Sidearms[sidearm.name].value, self.player), sidearm.value)

    def test_each_sidearm_needs_its_item(self):
        needed = {Sidearms.VOLT_HATCHET, *movement_sidearms}
        gated = [s for s in sidearm_rules if ShuffledSidearms[s.type.name].classification == ItemClassification.progression]
        self.assertEqual({s.type for s in gated}, needed)
        for shortcut in gated:
            sidearm = ShuffledSidearms[shortcut.type.name].value
            with self.subTest(sidearm):
                state = CollectionState(self.multiworld)
                for item in self.multiworld.itempool:
                    if item.name != sidearm:
                        state.collect(item, prevent_sweep=True)
                state.sweep_for_advancements()
                self.assertFalse(state.has(shortcut.type.value, self.player))
                state.collect(self.world.create_item(sidearm))
                state.sweep_for_advancements()
                self.assertTrue(state.has(shortcut.type.value, self.player))


class TestSidearmShuffleTightPool(MinaTestBase):
    options = {
        "sidearm_shuffle": True,
        "goal": "fixGenerators",
        "goal_generators": 1,
        "generator_pool": ["Astral Orrery"],
        "bone_up_cap": "perUpgrade",
        "ability_rando": ["Burrow", "Swim", "Climb", "Bounce", "Carry", "Spring"],
        "kear_rando": "vanilla",
    }

    def test_every_sidearm_is_given_once(self):
        pool = [item.name for item in self.multiworld.itempool if item.name in SHUFFLED]
        start = [item.name for item in self.multiworld.precollected_items[self.player] if item.name in SHUFFLED]
        self.assertCountEqual(pool + start, SHUFFLED)
        self.assertTrue(start, "expected this pool to be too small for every sidearm")
        for name in start:
            self.assertFalse(self.world.create_item(name).advancement, name)
        self.assertEqual(len(self.multiworld.itempool), len(self.multiworld.get_unfilled_locations(self.player)))
