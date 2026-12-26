# Sand3D-Bench, object by object

100 of the 600 objects of [Sand3D-Bench](https://huggingface.co/datasets/Sandflow/sand3d-bench). Claude Haiku 5.5 sees four views and writes the program that rebuilds the shape. One try, medium effort. The same data is in [data/benchmark.json](data/benchmark.json).

## By kind of object

| | Objects | Built, sand3d | Built, three.js | F-score, sand3d | F-score, three.js | Built only, sand3d | Built only, three.js |
|---|---:|---:|---:|---:|---:|---:|---:|
| Manufactured | 50 | 46 | 50 | 0.533 | 0.574 | 0.580 | 0.574 |
| Plants and rocks | 50 | 46 | 49 | 0.497 | 0.559 | 0.541 | 0.571 |
| All | 100 | 92 | 99 | 0.515 | 0.567 | 0.560 | 0.572 |

three.js scores higher on 55 objects, sand3d on 33, and 12 are ties (a gap of 0.02 or less).

## Programs that didn't build

sand3d checks the geometry as it runs, so most of its errors say what is wrong. The messages are cut short, as in my log.

| Object | Language | Error |
|---|---|---|
| `nature-4525298e4ce727b36ad6` | sand3d | ValueError: stroke: the band 50 wide crosses itself… |
| `nature-860b41dca633f381435e` | sand3d | ValueError: at: 'pebble' was used up by at(pebble, ...)… |
| `nature-a4a60a06dcaaebfbe39d` | sand3d | ValueError: body: top runs from y = -60 to 220, the plan… |
| `nature-c5e93a4c9954692c126f` | three.js | TypeError: THREE.Cylinder is not a constructor |
| `nature-cde112f87f71a44105a5` | sand3d | Out of memory (6 GB) |
| `objaverse-44f3cc38a71c41bcbf7bac32e48dc2e7` | sand3d | NothingCut: cut: no tool cuts into 'body'… |
| `objaverse-6f07ade7a00149fdba3d68ca37d33cd0` | sand3d | ValueError: fillet: 18 on the edges 'top' of 'bun'… |
| `objaverse-99ca30067d8d421e8bd18615bb8f2d3c` | sand3d | ValueError: group: 'hatch' is passed 3 times… |
| `objaverse-b2fbf0509cfa4b129842044772e4ee1c` | sand3d | ValueError: assembly: 'capital' is passed 2 times… |

One game object also failed, in sand3d: the round wooden shield, on an undefined variable.

Three sand3d programs went over my first limits, 240 seconds and 3 GB. I ran them again with 600 seconds and 6 GB: two were built, in 256 and 482 seconds, and one ran out of memory again. This was on an Arm Mac emulating x86, so the times say little about sand3d itself.

## All 100 objects

Sorted by gap: three.js does best at the top, sand3d at the bottom. A score of 0 marked with * is a program that didn't build.

| Object | F-score, sand3d | F-score, three.js | Gap | Time, sand3d | Time, three.js | Cost, sand3d | Cost, three.js |
|---|---:|---:|---:|---:|---:|---:|---:|
| `nature-cde112f87f71a44105a5` | 0 * | 0.748 | +0.748 | 20 s | 16 s | $0.0024 | $0.0022 |
| `nature-a4a60a06dcaaebfbe39d` | 0 * | 0.633 | +0.633 | 31 s | 13 s | $0.0035 | $0.0017 |
| `nature-860b41dca633f381435e` | 0 * | 0.549 | +0.549 | 26 s | 18 s | $0.0032 | $0.0024 |
| `objaverse-99ca30067d8d421e8bd18615bb8f2d3c` | 0 * | 0.496 | +0.496 | 31 s | 26 s | $0.0036 | $0.0031 |
| `objaverse-8fc0dd3a3bb34607b8f0340edce043e6` | 0.155 | 0.615 | +0.460 | 21 s | 24 s | $0.0026 | $0.0028 |
| `objaverse-b2fbf0509cfa4b129842044772e4ee1c` | 0 * | 0.453 | +0.453 | 28 s | 13 s | $0.0031 | $0.0015 |
| `nature-4525298e4ce727b36ad6` | 0 * | 0.425 | +0.425 | 15 s | 28 s | $0.0018 | $0.0032 |
| `objaverse-1192a169689d470e8d3398cc417fa5c8` | 0.416 | 0.819 | +0.403 | 9 s | 15 s | $0.0012 | $0.0017 |
| `objaverse-656fca269cb042e68b1fb5b629bfa873` | 0.297 | 0.686 | +0.389 | 16 s | 10 s | $0.0020 | $0.0012 |
| `objaverse-6f07ade7a00149fdba3d68ca37d33cd0` | 0 * | 0.384 | +0.384 | 20 s | 9 s | $0.0025 | $0.0011 |
| `nature-384e823bc251254e9e88` | 0.404 | 0.773 | +0.369 | 20 s | 17 s | $0.0025 | $0.0022 |
| `objaverse-d2032e29710e4ffd95f90078f9456e5f` | 0.223 | 0.513 | +0.290 | 14 s | 10 s | $0.0018 | $0.0011 |
| `nature-0455efd535a8d5ee3879` | 0.427 | 0.708 | +0.281 | 31 s | 24 s | $0.0034 | $0.0028 |
| `objaverse-592b427a73e248978428e223aa88f1e9` | 0.245 | 0.499 | +0.254 | 18 s | 16 s | $0.0022 | $0.0019 |
| `nature-0893e0913e680a7789cc` | 0.500 | 0.722 | +0.222 | 18 s | 16 s | $0.0022 | $0.0017 |
| `nature-3d3b7c6dbd7c5a5a3504` | 0.712 | 0.917 | +0.205 | 16 s | 13 s | $0.0020 | $0.0016 |
| `nature-acb1fa9c97b5d5608647` | 0.604 | 0.796 | +0.192 | 22 s | 20 s | $0.0025 | $0.0024 |
| `nature-1d080fa5c91088483a90` | 0.449 | 0.635 | +0.186 | 24 s | 15 s | $0.0026 | $0.0016 |
| `nature-01fe3232db9a4aa4d881` | 0.464 | 0.648 | +0.184 | 25 s | 26 s | $0.0030 | $0.0029 |
| `nature-7b6c62dcbdda14aeebf3` | 0.223 | 0.394 | +0.171 | 28 s | 10 s | $0.0033 | $0.0012 |
| `nature-0f2ea344b581888e6697` | 0.414 | 0.584 | +0.170 | 30 s | 22 s | $0.0034 | $0.0025 |
| `nature-5def1e9df1327ed53ea3` | 0.284 | 0.453 | +0.169 | 24 s | 20 s | $0.0024 | $0.0024 |
| `objaverse-10723ffce403434ea41a28378288ae93` | 0.356 | 0.525 | +0.169 | 21 s | 13 s | $0.0024 | $0.0016 |
| `objaverse-a8c5adfd16d8477ea03d26179d8333d3` | 0.204 | 0.359 | +0.155 | 8 s | 8 s | $0.0011 | $0.0009 |
| `objaverse-79f0a927d84b4b9da06433580cf2300b` | 0.215 | 0.369 | +0.154 | 29 s | 20 s | $0.0035 | $0.0025 |
| `objaverse-3ff006d296224ad1b8a85ea3bcfc0870` | 0.589 | 0.733 | +0.144 | 16 s | 15 s | $0.0020 | $0.0020 |
| `nature-d3b690da3f74e739287d` | 0.233 | 0.364 | +0.131 | 18 s | 21 s | $0.0022 | $0.0026 |
| `objaverse-d3120a96949844029e4a241f8b4959e9` | 0.478 | 0.607 | +0.129 | 17 s | 15 s | $0.0020 | $0.0019 |
| `objaverse-1e4b2643b1374d10a827e7cc8e43f37b` | 0.371 | 0.499 | +0.128 | 11 s | 9 s | $0.0014 | $0.0011 |
| `nature-05b778bdd7c345debb84` | 0.533 | 0.652 | +0.119 | 20 s | 21 s | $0.0023 | $0.0025 |
| `nature-c3457d4f0c579adad3cf` | 0.598 | 0.707 | +0.109 | 17 s | 20 s | $0.0021 | $0.0025 |
| `nature-5586dfc4ab49e2930968` | 0.612 | 0.718 | +0.106 | 26 s | 13 s | $0.0026 | $0.0014 |
| `nature-08ad881f6e8ac754de1d` | 0.114 | 0.219 | +0.105 | 36 s | 18 s | $0.0038 | $0.0021 |
| `nature-12252001eb187cd73103` | 0.351 | 0.447 | +0.096 | 25 s | 26 s | $0.0031 | $0.0030 |
| `objaverse-899904f138e041ba89825f418aebcd7a` | 0.884 | 0.980 | +0.096 | 19 s | 10 s | $0.0019 | $0.0012 |
| `nature-0960aa0cce45a6c58f80` | 0.559 | 0.652 | +0.093 | 41 s | 44 s | $0.0050 | $0.0051 |
| `nature-736d50192253cfde4a1e` | 0.325 | 0.411 | +0.086 | 21 s | 13 s | $0.0024 | $0.0016 |
| `nature-8d5959c522a1acde235b` | 0.375 | 0.447 | +0.072 | 39 s | 34 s | $0.0044 | $0.0041 |
| `nature-b69949bbe085c4b45b94` | 0.501 | 0.567 | +0.066 | 50 s | 35 s | $0.0056 | $0.0042 |
| `objaverse-117c33114f2a451c8d2e3d7d6f62f90a` | 0.475 | 0.534 | +0.059 | 18 s | 13 s | $0.0022 | $0.0015 |
| `objaverse-ba798d19404e4669b61f1cc876563ddd` | 0.606 | 0.663 | +0.057 | 19 s | 11 s | $0.0022 | $0.0012 |
| `nature-811905bb05013eb21c81` | 0.489 | 0.540 | +0.051 | 13 s | 17 s | $0.0016 | $0.0020 |
| `nature-6b8f00aa25001539642a` | 0.246 | 0.296 | +0.050 | 14 s | 11 s | $0.0018 | $0.0014 |
| `objaverse-f90a6a8a272e44febc69ade8d8d5bb8e` | 0.363 | 0.410 | +0.047 | 50 s | 19 s | $0.0059 | $0.0022 |
| `objaverse-c0aa7f4203b84ad99fed9993fed58359` | 0.418 | 0.463 | +0.045 | 28 s | 19 s | $0.0032 | $0.0022 |
| `objaverse-ea769d7a3ada49048454cd0a58fa4c52` | 0.937 | 0.982 | +0.045 | 15 s | 9 s | $0.0015 | $0.0011 |
| `nature-c286e0e964e8d9925f0f` | 0.614 | 0.655 | +0.041 | 10 s | 11 s | $0.0013 | $0.0015 |
| `objaverse-44f3cc38a71c41bcbf7bac32e48dc2e7` | 0 * | 0.041 | +0.041 | 14 s | 12 s | $0.0017 | $0.0015 |
| `nature-afa89f84c6e18ea296e9` | 0.670 | 0.708 | +0.038 | 23 s | 16 s | $0.0028 | $0.0017 |
| `objaverse-dc5b230487ca43d5a1c0c6b21e144e7d` | 0.268 | 0.296 | +0.028 | 24 s | 35 s | $0.0027 | $0.0038 |
| `nature-7143b15e2671a1dcafcf` | 0.639 | 0.666 | +0.027 | 29 s | 18 s | $0.0029 | $0.0022 |
| `objaverse-2f56904d408b416aa1ccececa0a0ab2a` | 0.951 | 0.977 | +0.026 | 13 s | 8 s | $0.0015 | $0.0008 |
| `objaverse-f13afbfa6c8748bc84e640bcd18fcc99` | 0.884 | 0.908 | +0.024 | 28 s | 10 s | $0.0031 | $0.0011 |
| `nature-258c4766967e9b59d76f` | 0.896 | 0.918 | +0.022 | 16 s | 15 s | $0.0019 | $0.0017 |
| `objaverse-ea162d061f52466f95d15895c1811d23` | 0.910 | 0.931 | +0.021 | 11 s | 11 s | $0.0013 | $0.0012 |
| `objaverse-f79d8e4ee82c44b495ed623f14796b62` | 0.591 | 0.611 | +0.020 | 35 s | 23 s | $0.0040 | $0.0027 |
| `objaverse-eb172055a1a845019a6efe8217d390ce` | 0.937 | 0.952 | +0.015 | 16 s | 13 s | $0.0020 | $0.0016 |
| `nature-83b654c2f6d4c3982433` | 0.566 | 0.579 | +0.013 | 13 s | 12 s | $0.0016 | $0.0014 |
| `nature-8109c6cc2cf4960644ec` | 0.332 | 0.344 | +0.012 | 13 s | 17 s | $0.0017 | $0.0018 |
| `nature-0147f87c2f17318caf88` | 0.403 | 0.412 | +0.009 | 19 s | 27 s | $0.0052 | $0.0028 |
| `objaverse-137de4bfdffd48f69b766e14ecec8c05` | 0.886 | 0.894 | +0.008 | 22 s | 12 s | $0.0025 | $0.0014 |
| `simready-screen_hospital_b06` | 0.001 | 0.000 | -0.001 | 22 s | 15 s | $0.0023 | $0.0017 |
| `nature-59bc7e23f9f890fa9d48` | 0.719 | 0.713 | -0.006 | 15 s | 12 s | $0.0019 | $0.0015 |
| `objaverse-c3d282f8b880441ca92a32877723466b` | 0.712 | 0.706 | -0.006 | 14 s | 11 s | $0.0014 | $0.0013 |
| `nature-b229d45480eae3142606` | 0.997 | 0.988 | -0.009 | 15 s | 14 s | $0.0018 | $0.0013 |
| `nature-8d6019b17befaac0e325` | 0.552 | 0.539 | -0.013 | 33 s | 16 s | $0.0038 | $0.0021 |
| `objaverse-ab2fc3212c9d41108d861ffcc668df95` | 0.276 | 0.257 | -0.019 | 10 s | 14 s | $0.0014 | $0.0016 |
| `objaverse-86d3b3b0f65c45009ce812a3b8844365` | 0.767 | 0.738 | -0.029 | 16 s | 16 s | $0.0018 | $0.0018 |
| `objaverse-b40082ddc871471abfe6cfb6f60664ed` | 0.773 | 0.744 | -0.029 | 15 s | 11 s | $0.0018 | $0.0012 |
| `simready-kitchenware_spatula_m01` | 0.955 | 0.925 | -0.030 | 17 s | 17 s | $0.0021 | $0.0020 |
| `objaverse-5e2ad79954e74533a477140c000b5119` | 0.639 | 0.606 | -0.033 | 13 s | 10 s | $0.0016 | $0.0012 |
| `nature-db2a19d52ad57ae186f7` | 0.403 | 0.360 | -0.043 | 27 s | 23 s | $0.0033 | $0.0024 |
| `objaverse-32c04a4605d7466687cf10ae7cd85c11` | 0.838 | 0.793 | -0.045 | 21 s | 14 s | $0.0024 | $0.0015 |
| `nature-66a90e13e0c313b3b596` | 0.399 | 0.348 | -0.051 | 12 s | 18 s | $0.0016 | $0.0022 |
| `nature-a11cb24ebfcbc149f29f` | 0.613 | 0.558 | -0.055 | 28 s | 16 s | $0.0032 | $0.0019 |
| `objaverse-86a75af5194b4f47875014c53f8fb2b1` | 0.365 | 0.309 | -0.056 | 12 s | 19 s | $0.0015 | $0.0019 |
| `objaverse-23b3d2c733764a6d9917bc46cc88c822` | 0.538 | 0.481 | -0.057 | 18 s | 14 s | $0.0021 | $0.0018 |
| `nature-c7e749f2ef1fa49bc3ba` | 0.805 | 0.747 | -0.058 | 31 s | 22 s | $0.0035 | $0.0026 |
| `nature-3bcd0089453a60eaa63c` | 0.701 | 0.636 | -0.065 | 15 s | 14 s | $0.0020 | $0.0018 |
| `objaverse-330226f096c4486d950115adca868ec3` | 0.407 | 0.333 | -0.074 | 24 s | 11 s | $0.0024 | $0.0014 |
| `objaverse-65e2e07db2be4d9eb589e3c3b23f23dc` | 0.490 | 0.414 | -0.076 | 36 s | 18 s | $0.0041 | $0.0021 |
| `simready-environment_barricade_a01` | 0.735 | 0.653 | -0.082 | 20 s | 10 s | $0.0023 | $0.0013 |
| `objaverse-16773b673ec144adb10477c311575786` | 1.000 | 0.916 | -0.084 | 13 s | 11 s | $0.0017 | $0.0014 |
| `nature-9db027e55c686d150a99` | 0.510 | 0.422 | -0.088 | 27 s | 20 s | $0.0033 | $0.0025 |
| `objaverse-a58004aa51de4a78a0a81e4da06b776e` | 0.797 | 0.704 | -0.093 | 20 s | 12 s | $0.0024 | $0.0014 |
| `objaverse-9c30e12f40ba4866bd2569af38095b50` | 0.342 | 0.247 | -0.095 | 18 s | 13 s | $0.0021 | $0.0014 |
| `nature-a1a83d7d9287ff8c0b37` | 0.747 | 0.647 | -0.100 | 20 s | 17 s | $0.0025 | $0.0022 |
| `objaverse-30eb1bb7c1ae48fa97a500fe4e8faf66` | 0.615 | 0.457 | -0.158 | 26 s | 20 s | $0.0025 | $0.0021 |
| `nature-01d73658989de8e95f63` | 0.871 | 0.711 | -0.160 | 26 s | 14 s | $0.0029 | $0.0017 |
| `objaverse-2e2a03b0f08148119793c3f3c355579e` | 0.576 | 0.390 | -0.186 | 17 s | 12 s | $0.0021 | $0.0013 |
| `nature-24a590842f7055d03e2a` | 0.670 | 0.471 | -0.199 | 57 s | 16 s | $0.0065 | $0.0021 |
| `nature-e8d509a00f198cd4352a` | 0.688 | 0.439 | -0.249 | 37 s | 19 s | $0.0043 | $0.0023 |
| `nature-2ef67284fcef6a76eb6d` | 0.844 | 0.575 | -0.269 | 22 s | 16 s | $0.0026 | $0.0017 |
| `objaverse-d1e9b1b783094eb4895ad725c6404349` | 0.788 | 0.518 | -0.270 | 14 s | 12 s | $0.0014 | $0.0014 |
| `objaverse-baee1591d1c44f74adf376fb5b6d2edb` | 0.863 | 0.561 | -0.302 | 36 s | 16 s | $0.0038 | $0.0019 |
| `objaverse-5c50e78e4772488688cbbc2968e6a230` | 0.686 | 0.383 | -0.303 | 34 s | 14 s | $0.0038 | $0.0015 |
| `nature-c5e93a4c9954692c126f` | 0.382 | 0 * | -0.382 | 29 s | 16 s | $0.0034 | $0.0018 |
| `nature-10b849e63de436bae446` | 0.845 | 0.407 | -0.438 | 24 s | 15 s | $0.0029 | $0.0019 |
| `objaverse-4604a7b93eb64f45bee77cca53138b86` | 0.850 | 0.385 | -0.465 | 6 s | 7 s | $0.0009 | $0.0007 |
| `nature-9d790cab831c58748b82` | 0.587 | 0.111 | -0.476 | 16 s | 17 s | $0.0020 | $0.0018 |
