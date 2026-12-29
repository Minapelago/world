from BaseClasses import ItemClassification
from .. import ItemTypeEnum
from ...constants import ITEMS_OFFSET_SIDEARMS


# ID order is the game's sidearm order (item types 21 to 33). The Fishing Rod has its own progressive item.
class ShuffledSidearms(ItemTypeEnum):
    VOLT_HATCHET = ("Volt Hatchet", ITEMS_OFFSET_SIDEARMS, ItemClassification.progression)
    GYRO_DAGGER = ("Gyro Dagger", ITEMS_OFFSET_SIDEARMS+1, ItemClassification.useful)
    RECALL_DISC = ("Recall Disc", ITEMS_OFFSET_SIDEARMS+2, ItemClassification.useful)
    DYNAMO_LANTURN = ("Dynamo Lanturn", ITEMS_OFFSET_SIDEARMS+3, ItemClassification.useful)
    DRIVER_DRILL = ("Driver Drill", ITEMS_OFFSET_SIDEARMS+4, ItemClassification.progression)
    BOUNDING_BOMBS = ("Bounding Bombs", ITEMS_OFFSET_SIDEARMS+5, ItemClassification.useful)
    IRON_STEED = ("Iron Steed", ITEMS_OFFSET_SIDEARMS+6, ItemClassification.progression)
    HOLLOWERS_ROCKS = ("Hollowers Rocks", ITEMS_OFFSET_SIDEARMS+7, ItemClassification.useful)
    FOG_THROWER = ("Fog Thrower", ITEMS_OFFSET_SIDEARMS+8, ItemClassification.useful)
    BECKONING_COLLAR = ("Beckoning Collar", ITEMS_OFFSET_SIDEARMS+9, ItemClassification.useful)
    MIST_JAR = ("Mist Jar", ITEMS_OFFSET_SIDEARMS+10, ItemClassification.progression)
    GNAWING_GHOSTS = ("Gnawing Ghosts", ITEMS_OFFSET_SIDEARMS+11, ItemClassification.useful)
    DEFLECTOR_PARASOL = ("Deflector Parasol", ITEMS_OFFSET_SIDEARMS+12, ItemClassification.progression)
