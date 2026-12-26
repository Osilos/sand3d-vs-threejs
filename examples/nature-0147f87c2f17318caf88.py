import sand3d as s3d


def olive_garden(seed=7):
    base = mound(seed=seed)
    bed = sand_bed(seed=seed)
    stones = rock_group(seed=seed + 2)
    bushes = bush_group(seed=seed + 4)
    trees = [
        s3d.at(olive_tree("olive_tall", 230, seed=seed + 10), x=-120, y=-40, z=110),
        s3d.at(olive_tree("olive_low", 170, seed=seed + 20), x=150, y=60, z=110),
    ]
    return s3d.assembly("olive_garden", base, bed, stones, bushes, *trees)


def mound(w=520, d=380, h=110, seed=3):
    solid = s3d.extrude("mound", s3d.superellipse(w, d, n=3, taper=0.15), h)
    solid = s3d.soften(solid, 18)
    solid = s3d.displace(solid, 9, 140, seed=seed)
    s3d.material(solid, "soil", color="#4f4a36")
    return solid


def sand_bed(w=380, d=250, h=110, seed=3):
    bed = s3d.extrude("sand_bed", s3d.superellipse(w, d, n=3), 6)
    s3d.material(bed, "sand", color="#c9b990")
    bed = s3d.at(bed, z=h - 4)
    sites = s3d.scatter(160, (200, 120, 2), seed=seed + 1, on=s3d.Frame((0, 0, h)))
    pebble = s3d.sphere("pebble", 7)
    s3d.material(pebble, "sand", color="#e4dcc6")
    pebbles = s3d.at(pebble, on=sites)
    return s3d.group("sand_and_pebbles", bed, *pebbles)


def rock_group(seed=5, h=110):
    rock = s3d.scale(s3d.sphere("rock", 40), (1, 1, 0.6))
    s3d.material(rock, "rock", color="#8a8a80")
    sites = s3d.scatter(22, (120, 90, 2), seed=seed, on=s3d.Frame((0, 0, h - 6)))
    return s3d.group("rocks", *s3d.at(rock, on=sites))


def bush_group(seed=9, h=110):
    bush = s3d.sphere("bush", 36)
    s3d.material(bush, "moss", color="#2f4a2a")
    sites = s3d.scatter(9, (140, 100, 2), seed=seed, on=s3d.Frame((0, 0, h)))
    return s3d.group("bushes", *s3d.at(bush, on=sites))


def olive_tree(name, length, seed=1):
    axes = s3d.branches(length, 10, levels=3, children=3, angle=40, jitter=0.2,
                        seed=seed, wander=12, droop=8)
    limbs = []
    for a in axes:
        limb = s3d.wire(a.name, a.path, a.d)
        s3d.material(limb, "bark", color="#5b4a3a")
        limbs.append(limb)
    leaves = s3d.tufts("leaves", axes.tips, 22, 6, blades=4, lean=25,
                       shape="blade", seed=seed + 1)
    s3d.material(leaves, "leaf", color="#6f8f55")
    return s3d.group(name, *limbs, leaves)
