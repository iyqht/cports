pkgname = "fcitx5-bamboo"
pkgver = "1.0.11"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_INSTALL_PREFIX=/usr",
    "-DCMAKE_INSTALL_LIBDIR=/usr/lib",
]
cmake_dir = f"{pkgname}-{pkgver}"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "go",
    "ninja",
    "pkgconf",
]
makedepends = [
    "fcitx5-devel",
    "gettext-devel",
]
pkgdesc = "Bamboo (Vietnamese Input Method) engine support for Fcitx"
license = "LGPL-2.1-or-later"
url = "https://github.com/fcitx/fcitx5-bamboo"
source = [
    f"{url}/archive/{pkgver}.tar.gz",
    "https://github.com/BambooEngine/bamboo-core/archive/master.tar.gz",
]
sha256 = [
    "8325f8c3d9e4f55e07d5ccd0c0d698e1f7fae703a89c0157613a27200284f68e",
    "f1d9336d4de743364bb85da1e2c18f0837d9d31a83b470ce8db0cabdb1f2472f",
]
restricted = "It just wouldn't work, try fcitx5-lotus instead"


def patch(self):
    self.rm(f"{pkgname}-{pkgver}/bamboo/bamboo-core", recursive=True)

    self.mv("bamboo-core-master", f"{pkgname}-{pkgver}/bamboo/bamboo-core")
