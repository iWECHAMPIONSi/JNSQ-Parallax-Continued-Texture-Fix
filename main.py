from pathlib import Path
import os
import shutil

# you might want to make a copy instead and do this in a more controlled environment, to do that just make a textures folder and copy the JNSQ_Textures_PluginData folder and use those paths instead if you so choose
textures_str: str = r"C:\Program Files (x86)\Steam\steamapps\common\Kerbal Space Program\GameData\JNSQ_ParallaxScatters\Scaled\Textures" # replace with actual path to JNSQ_ParallaxScatters if needed
jnsq_str: str = r"C:\Program Files (x86)\Steam\steamapps\common\Kerbal Space ProgramsGameData\JNSQ\JNSQ_Textures\PluginData" # replace with actual path to JNSQ_Textures\PluginData if needed

textures_path: Path = Path(textures_str)

def make_planet_folder(name: str) -> str:
    path: Path = textures_path / name / 'PluginData'
    path.mkdir(parents=True, exist_ok=True)
    return textures_str + "\\" + name + '\\' + 'PluginData' + '\\'

def copy_files(name: str, path: str):
    height_map: str = r"\\" + name + '_heightmap.dds'
    color_map: str = r"\\" + name

    if os.path.isfile(jnsq_str + color_map + '_color.dds'):
        color_map += '_color.dds'
    else:
        color_map += '00.dds'
    normal_map: str = r"\\" + name + "01.dds"

    n_height_map: str = path + height_map
    n_color_map: str = path + color_map
    n_normal_map: str = path + normal_map

    shutil.copyfile(jnsq_str + height_map, path + height_map)
    shutil.copyfile(jnsq_str + color_map, path + color_map)
    shutil.copyfile(jnsq_str + normal_map, path + normal_map)

    os.rename(n_height_map, path + name + '_Height.dds')
    os.rename(n_color_map, path + name + '_Color.dds')
    os.rename(n_normal_map, path + name + '_Normal.dds')

    # I have no idea if this part is nessesary, probably not as Adamikuns config removes the atmospheric overlay entirely that Parallax does 
    atmo_map: str = r"\\" + name + "_gradient.dds"

    if os.path.isfile(jnsq_str + atmo_map):
        shutil.copyfile(jnsq_str + atmo_map, path + atmo_map)
        os.rename(path + atmo_map, path + name + '_Atmo.dds')

planets: list[str] = ["Kerbin",
    "Mun",
    "Minmus",

    "Moho",

    "Eve",
    "Gilly",

    "Duna",
    "Ike",

    "Dres",
    "Dak",

    "Laythe",
    "Vall",
    "Tylo",
    "Bop",
    "Pol",

    "Eeloo",
    "Tam",
    "Celes",

    "Talos",
    "Riga",
    "Huygen",
    "Aden",
    "Krel",

    "Hamek",
    'Edna',

    "Nara",
    "Amos",
    "Enon",
    "Prax"]
for planet in planets:
    folder: str = make_planet_folder(planet)

    copy_files(planet, folder)

# theoretically you can also use this for GPP and GEP (if there is going to be a config needed/made for GEP)
# all you would need to do is do the same thing but use the path to GPP's textures too if needed (I haven't looked into it yet)
