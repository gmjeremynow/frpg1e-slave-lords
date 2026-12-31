"""Map list: key -> (scene name, journal folder, source file, scale, feet per square, trace style, extra tracer args)."""
U = "/mnt/user-data/uploads/"
A1 = U + "1729967-SlavePitsOfTheUndercity_Maps/"
A2 = U + "1729967-A2_SecretOfTheSlaversStockade_Maps/"
A3 = U + "1729967-A3_AssaultOnTheAerieOfTheSlaveLords_MAPS/"
A4 = U + "1729967-A4_Maps/"
UPKEEP = ["--keep", "400,1150,3250,1850", "--keep", "830,260,2800,740"]
FORTKEEP = ["--keep", "400,1230,3250,5340", "--keep", "830,260,2800,740"]
PAIRS = ["--novoid", "--noband", "--pairs", "20", "--linelen", "50", "--doorcol", "15,8,90,170,60,130"]
BLACK = ["--void", "0,14", "--neutral", "40", "--noband", "--minvoid", "20000"]
DARK = ["--minvoid", "60000"]
MAPS = [
 ("a1temple", "A1: The Temple of Highport", A1 + "SlavePitsOfTheUndercity_TempleLevel_3430x4480_NoGrid.webp", 1, 5, DARK),
 ("a1templeb", "A1: The Temple of Highport (Variant B)", A1 + "SlavePitsOfTheUndercity_TempleLevel_3430x4480_NoGrid_VarB.webp", 1, 5, "a1temple"),
 ("a1templec", "A1: The Temple of Highport (Variant C)", A1 + "SlavePitsOfTheUndercity_TempleLevel_3430x4480_NoGrid_VarC.webp", 1, 5, "a1temple"),
 ("a1sewer", "A1: The Temple Sewers", A1 + "SlavePitsOfTheUndercity_SewerLevel_6510x4550_NoGrid.webp", 1, 5, ["--minvoid", "5000"]),
 ("a2fort", "A2: The Slavers' Stockade (Ground Floor)", A2 + "A2_Stockade_GroundFloor_3640x5810_NoGrid.webp", 1, 5, PAIRS + FORTKEEP),
 ("a2fort2", "A2: The Slavers' Stockade (Second Floor)", A2 + "A2_Stockade_2ndFloor_3640x5810_NoGrid.webp", 1, 5, PAIRS + UPKEEP),
 ("a2fort3", "A2: The Slavers' Stockade (Third Floor)", A2 + "A2_Stockade_3rdFloor_3640x5810_NoGrid.webp", 1, 5, PAIRS + UPKEEP),
 ("a2fort4", "A2: The Slavers' Stockade (Fourth Floor)", A2 + "A2_Stockade_4thFloor_3640x5810_NoGrid.webp", 1, 5, PAIRS + UPKEEP),
 ("a2gate2", "A2: Gatehouse (Second Floor)", A2 + "A2_Gatehouse_2ndFloor_2940x700_NoGrid.webp", 1, 5, PAIRS),
 ("a2gate3", "A2: Gatehouse (Third Floor)", A2 + "A2_Gatehouse_3rdFloor_2940x700_NoGrid.webp", 1, 5, PAIRS),
 ("a2gate4", "A2: Gatehouse (Fourth Floor)", A2 + "A2_Gatehouse_4thFloor_2940x700_NoGrid.webp", 1, 5, PAIRS),
 ("a2curtain2", "A2: Curtain Wall (Second Floor)", A2 + "A2_CurrtainWall_2ndFloor_2100x560_NoGrid.webp", 1, 5, PAIRS),
 ("a2curtain3", "A2: Curtain Wall (Third Floor)", A2 + "A2_CurrtainWall_3rdFloor_2100x560_NoGrid.webp", 1, 5, PAIRS),
 ("a2area34", "A2: Area 34 (Second Floor Guard Tower)", A2 + "A2_Area34_980x1540_NoGrid.webp", 1, 5, PAIRS),
 ("a2dungeon", "A2: The Slavers' Dungeon", A2 + "A2_Dungeon_5530x6440_NoGrid.webp", 1, 5, DARK),
 ("a3caves", "A3: The Caves of the Drachensgrab", A3 + "A3_CaveMap_5180x6440_NoGrid.webp", 1, 5, DARK),
 ("a3city", "A3: The City of Suderham", A3 + "A3_City_VersionA_8400x8750_NoGrid.webp", 50 / 70, 5, None),
 ("a3cityroof", "A3: The City of Suderham (Roofs)", A3 + "A3_City_VersionB_Roof_8400x8750_NoGrid.webp", 50 / 70, 5, None),
 ("a3catacombs", "A3: The Catacombs of Suderham", A3 + "A3_Sewer_4410x5740_NoGrid.webp", 1, 5, BLACK),
 ("a3island", "A3: The Aerie (Isle of the Slave Lords)", A3 + "A3_IslandMap_4200x4200_NoGrid.webp", 1, None, None),
 ("a3tavern", "A3: Tavern and Warehouse", A3 + "A3_BonusMap_TavernAndWarehouse_3220x1890_NoGrid.webp", 1, 5, PAIRS),
 ("a3warehouse", "A3: Three Warehouses", A3 + "A3_BonusMap_ThreeStoryWarehouse_3150_2100_NoGrid.webp", 1, 5, PAIRS),
 ("a4dungeons", "A4: The Dungeons of the Slave Lords", A4 + "A4_DungeonsOfTheSlaveLords_10780x15820_NoGrid.webp", 50 / 70, 5, BLACK),
 ("a4area6", "A4: Area 6, Kingdom of the Kobolds", A4 + "A4_Dungeons_Area6_1960x2240_NoGrid.webp", 1, 5, BLACK),
 ("a4area10", "A4: Area 10, Crabs' Tunnels", A4 + "A4_Dungeons_Area10_1190x1750_NoGrid.webp", 1, 5, BLACK),
 ("a4area11", "A4: Area 11 to 12, Fearsome Fungus", A4 + "A4_Dungeons_Area11_1470x2170_Grid.webp", 1, 5, BLACK),
 ("a4area16", "A4: Area 16, Abode of the Myconids", A4 + "A4_Dungeons_Area16_3500x3500_NoGrid.webp", 1, 5, BLACK),
 ("a4area21", "A4: Area 21, Cave of the Bats", A4 + "A4_Dungeons_Area21_1540x1610_NoGrid.webp", 1, 5, BLACK),
 ("a4island", "A4: The Island in Flames", A4 + "A4_IslandOverview_4200x4200_NoGrid.webp", 1, None, None),
 ("a4docks", "A4: The Slums and Docks", A4 + "A4_SlumsAndDocks_5250x3990_NoGrid.webp", 1, 5, None),
 ("a4waterdragon", "A4: The Water Dragon", A4 + "A4_TheWaterDragon_3290x2030_NoGrid.webp", 1, 5, None),
]
